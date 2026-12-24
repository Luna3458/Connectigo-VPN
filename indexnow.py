"""After deployment, check Pages has propagated before sending the saved URL diff."""
import hashlib
import json
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def verify(url, expected):
    for delay in (0, 3, 8, 15):
        time.sleep(delay)
        try:
            with urlopen(url, timeout=10) as response:
                if (response.status == 200 and response.url == url
                        and hashlib.sha256(response.read()).hexdigest() == expected):
                    print("HTTP 200 verified", url, flush=True)
                    return
                print("Unexpected content or redirect", response.status, url)
        except OSError as exc:
            print("Waiting for Pages", url, exc)
    raise RuntimeError(f"Could not verify deployed content at {url}")


def notify(base, key, urls):
    if not urls:
        print("IndexNow: no changed URLs to submit.")
        return
    site = Path("dist")
    current = json.loads((site / "pages-state.json").read_text())
    location = base + key + ".txt"
    for filename in [key + ".txt", "robots.txt", "sitemap.xml"]:
        verify(base + filename, hashlib.sha256((site / filename).read_bytes()).hexdigest())
    for url in urls:
        if not url.startswith(base):
            raise ValueError("Unexpected URL outside Pages site")
        if url in current:
            verify(url, current[url]["hash"])
    for start in range(0, len(urls), 10000):
        batch = urls[start:start + 10000]
        data = dict(host=urlsplit(base).hostname, key=key, keyLocation=location, urlList=batch)
        request = Request("https://api.indexnow.org/indexnow", data=json.dumps(data).encode(),
                          headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
        try:
            with urlopen(request, timeout=15) as response:
                status = response.status
        except HTTPError as exc:
            status = exc.code
        except OSError as exc:
            print(f"::warning::IndexNow network error (no HTTP response): {exc}")
            return
        print(f"IndexNow HTTP {status} for {len(batch)} URL(s): {batch}")
        if status == 202:
            print("Accepted, key verification pending.")
        elif status != 200:
            print(f"::warning::IndexNow HTTP {status}. Pages is already published.")
            return


if __name__ == "__main__":
    try:
        notify(**json.loads(Path("out/notify.json").read_text()))
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"::warning::IndexNow skipped: {exc}")
