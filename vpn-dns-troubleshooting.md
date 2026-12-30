# VPN 已连接，网页提示 DNS_PROBE_FINISHED_NXDOMAIN 怎么办？

明明 VPN 客户端显示连接成功，打开网页时却提示 DNS 解析失败？

如果遇到 `DNS_PROBE_FINISHED_NXDOMAIN`，可以按照以下步骤排查。

## 1. 检查是否只有一个网站打不开

先确认网址是否输入正确，再尝试访问其他常用网站。

如果多个网站同时出现解析错误，可以进一步检查设备的 DNS 和网络配置。

## 2. 使用命令测试 DNS 解析

在电脑终端中执行：

```bash
nslookup example.com
```

也可以将 `example.com` 替换成无法访问的网站域名。

| 查询结果 | 排查方向 |
|---|---|
| 返回 IP 地址 | 检查浏览器和代理配置 |
| NXDOMAIN | 检查域名是否正确及解析状态 |
| DNS request timed out | 检查 DNS 服务器连接 |

部分浏览器及代理客户端可能使用独立的 DNS 配置，因此命令查询结果需要结合实际访问情况判断。

## 3. 尝试恢复正常连接

- Windows 用户可以执行 `ipconfig /flushdns` 清理系统 DNS 缓存。
- 重新打开浏览器，测试同一个网站。
- 检查 VPN 客户端是否存在 DNS 配置冲突。
- 切换其他可用节点，对比连接情况。

如果经常遇到节点已连接却无法访问网页的问题，选择网络服务时，建议同时关注域名解析、线路稳定性和实际访问体验。

## 了解 Connectigo

如果你正在寻找适合自己的网络连接服务，不妨了解一下 Connectigo，点击下方链接即可注册。

👉 [立即注册 Connectigo](https://vpn005.connectigo.net/#/register?code=vqOU3uxP)

## 相关教程

- [浏览器能联网，其他软件却连不上？](app-proxy-settings-checklist.md)
- [手机热点能用，Wi-Fi 却连不上？](wifi-hotspot-troubleshooting.md)

## 参考资料

- [Cloudflare DNS 解析错误排查](https://developers.cloudflare.com/dns/troubleshooting/dns-probe-finished-nxdomain/)
- [Microsoft DNS 查询命令说明](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Microsoft DNS 缓存清理说明](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig)
