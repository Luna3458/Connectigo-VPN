# Docker pull 镜像拉取超时怎么办？Docker 网络排查指南

浏览器可以正常联网，但使用 Docker 拉取镜像时，却出现 `i/o timeout`、`TLS handshake timeout` 等错误？

可以通过以下几个步骤排查。

## 1. 检查 Docker Hub 是否可以访问

打开终端，执行：

```bash
curl -I --max-time 15 https://registry-1.docker.io/v2/
```

Windows PowerShell 用户可以使用 `curl.exe`。

如果返回 `401 Unauthorized` 并附带认证要求，说明当前网络已经能够连接镜像仓库。

如果请求超时，则需要进一步检查网络环境。

## 2. 检查 Docker 代理设置

Docker 的镜像拉取请求可能使用不同于浏览器的代理配置。

- **Windows / macOS**：打开 Docker Desktop 设置，检查 Proxies 中的代理配置。
- **Linux**：检查 Docker daemon 的代理配置和环境变量。

设置完成后，可以使用小型镜像进行测试。

```bash
docker pull hello-world
```

## 3. 根据错误提示定位问题

| 错误提示 | 排查方向 |
|---|---|
| i/o timeout | 网络连接超时 |
| TLS handshake timeout | HTTPS 连接异常 |
| unauthorized | 登录状态或访问权限 |
| 429 Too Many Requests | 请求频率或拉取限额 |

如果经常下载 Docker 镜像、GitHub 项目或 AI 模型，建议重点关注节点的持续下载速度、连接稳定性和流量需求。

## 了解 Connectigo

如果你正在寻找适合自己的网络连接服务，不妨了解一下 Connectigo，点击下方链接即可注册。

👉 [立即注册 Connectigo](https://vpn005.connectigo.net/#/register?code=vqOU3uxP)

## 相关教程

- [GitHub 下载速度慢、下载到一半失败怎么办？](github-download-speed-guide.md)
- [机场流量一个月 100GB 够用吗？](monthly-data-usage-guide.md)

## 参考资料

- [Docker 官方代理配置指南](https://docs.docker.com/engine/daemon/proxy/)
- [Docker Hub 故障排查](https://docs.docker.com/docker-hub/troubleshoot/)
