"""Run with Python 3.9+ and mistune==3.2.0. Only --live reads the deployed site."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen
from xml.etree import ElementTree as ET

import mistune


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def modified(path):
    stamp = git("log", "-1", "--format=%ct", "--", str(path)) or git("log", "-1", "--format=%ct")
    return datetime.fromtimestamp(int(stamp), timezone.utc).date().isoformat()


repo = os.environ.get("GITHUB_REPOSITORY") or git("remote", "get-url", "origin").split("github.com/")[-1].removesuffix(".git")
owner, name = repo.split("/")
host = owner.lower() + ".github.io"
default = f"https://{host}/" + ("" if name.lower() == host else name + "/")
cname = Path("CNAME")
base = os.environ.get("PAGES_URL", default).rstrip("/") + "/"
if cname.exists():
    domain = cname.read_text().strip().lower()
    if not re.fullmatch(r"[a-z0-9.-]+\.[a-z]+", domain):
        raise ValueError("Expected a single domain in CNAME")
    base = f"https://{domain}/"

out = Path("dist")
state_file = "pages-state.json"
files = [p for p in Path(".").glob("*.md") if re.fullmatch(r"(?!index$|readme$)[a-z0-9]+(?:[-_][a-z0-9]+)*", p.stem)]
routes = {p.name: p.with_suffix(".html").name for p in files}


class GuideHTML(mistune.HTMLRenderer):
    def link(self, text, url, title=None):
        source = url.removeprefix(f"https://github.com/{repo}/blob/main/").removeprefix("./")
        return super().link(text, routes.get(source, url), title)


def previous():
    # Read the last published output, not HEAD^ (which may have failed or been skipped).
    if "--live" not in sys.argv:
        return {}
    for attempt in range(3):
        try:
            query = f"?before={time.time_ns()}"
            with urlopen(base + state_file + query, timeout=10) as response:
                return json.load(response)
        except HTTPError as exc:
            if exc.code == 404:
                try:
                    with urlopen(base + "sitemap.xml" + query, timeout=10):
                        print("::warning::Live sitemap without page history. Skipping notifications.")
                        return None
                except HTTPError as check:
                    if check.code == 404:
                        print("First publication, no live sitemap.")
                        return {}
                except OSError as err:
                    print(err)
            print(exc)
        except (ValueError, OSError) as exc:
            print(exc)
        time.sleep(2 ** attempt)
    print("::warning::Previous site unavailable. Skipping notifications to avoid resubmission.")
    return None


def render(path, title, description, content):
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} · Connectigo</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{base}{path}">
<link rel="stylesheet" href="site.css">
</head>
<body>
<header><a class="brand" href="./"><svg aria-hidden="true" width="31" height="31" viewBox="0 0 32 32">
<rect width="32" height="32" rx="10" fill="#126353"/>
<path d="M7 18h4l4-10 3 16 3-10 2 4h3" stroke="white" stroke-width="2" stroke-linejoin="round" fill="none"/>
</svg>Connectigo</a><a href="./">教程目录</a></header>
<main>{content}</main>
<footer>Connectigo &nbsp; / &nbsp; 网络连接指南</footer>
</body>
</html>
"""


def build(old):
    # Use only the dedicated output folder. No Markdown, .git or build scripts in the artifact.
    out.mkdir(exist_ok=True)
    if any(out.iterdir()) and not (out / state_file).is_file():
        raise RuntimeError("Expected a clean dist directory")
    for stale in out.glob("*.html"):
        if stale.name not in routes.values() and stale.name != "index.html":
            stale.unlink()
    if cname.exists():
        shutil.copyfile(cname, out / "CNAME")
    else:
        (out / "CNAME").unlink(missing_ok=True)
    shutil.copyfile("site.css", out / "site.css")
    key, = [p for p in Path(".").glob("*.txt") if re.fullmatch("[a-zA-Z0-9]{16,32}", p.stem)]
    if key.read_bytes() != key.stem.encode():
        raise ValueError("IndexNow filename must match the entire file")
    for stale in out.glob("*.txt"):
        if stale.name not in ("robots.txt", key.name):
            stale.unlink()
    shutil.copyfile(key, out / key.name)
    md = mistune.create_markdown(renderer=GuideHTML(escape=True), plugins=["table"])
    pages = {}
    cards = []
    for src in files:
        raw = src.read_text(encoding="utf-8").strip()
        title, _, rest = raw.partition("\n")
        if not title.startswith("# "):
            raise ValueError(f"Missing title in {src}")
        title = title[2:].strip()
        path = routes[src.name]
        day = modified(src)
        cards.append((day, path, title))
        html = render(path, title, rest.strip().splitlines()[0][:155],
                      f'<article>{md(raw)}<a class="back" href="./">← 返回教程目录</a></article>')
        pages[path] = html, day

    intro = "从你遇到的问题出发，逐步检查设备设置、网络环境和应用连接。"
    links = "".join(
        f'<li><a href="{path}"><time datetime="{day}">{day}</time><span>{escape(title)}</span>'
        '<b aria-hidden="true">↗</b></a></li>' for day, path, title in sorted(cards, reverse=True))
    home = f'<h1>网络连接排查指南</h1><p class="intro">{intro}</p><nav aria-label="排查教程"><ul>{links}</ul></nav>'
    pages[""] = render("", "网络连接排查指南", intro, home), modified("build_pages.py")

    current = {}
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for path, (html, day) in sorted(pages.items()):
        url = base + path
        data = html.encode("utf-8")
        (out / (path or "index.html")).write_bytes(data)
        digest = hashlib.sha256(data).hexdigest()
        prior = (old or {}).get(url)
        if prior:
            day = prior["lastmod"] if prior["hash"] == digest else modified(".")
        current[url] = {"hash": digest, "lastmod": day}
        element = ET.SubElement(sitemap, "url")
        ET.SubElement(element, "loc").text = url
        ET.SubElement(element, "lastmod").text = day
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(out / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n")
    (out / state_file).write_text(json.dumps(current, indent=2))
    return current, key.stem


def delta(old, current):
    if old is None:
        return []
    return sorted(url for url in old.keys() | current.keys()
                  if url.startswith(base) and old.get(url, {}).get("hash") != current.get(url, {}).get("hash"))


if __name__ == "__main__":
    old = previous()
    current, key = build(old)
    changed = delta(old, current)
    Path("out").mkdir(exist_ok=True)
    Path("out/notify.json").write_text(json.dumps(dict(base=base, key=key, urls=changed)))
    print(f"{base} — {len(current)} pages, {len(changed)} changed URLs", changed)
