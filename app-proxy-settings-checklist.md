# 浏览器能联网，其他软件却连不上？代理设置排查清单

浏览器可以正常打开网页，桌面软件却提示连接失败？可以先比较两个应用使用的网络设置。浏览器可能使用独立代理，其他软件可能读取系统设置或使用自己的连接方式。

## 1. 确认问题范围

记录出问题的软件、报错时间和错误提示。用浏览器访问同一服务的网页入口（如果有），再确认其他软件是否正常联网。

## 2. 检查系统和浏览器设置

- **Windows 10 / 11**：打开“设置 → 网络和 Internet → 代理”，查看自动配置脚本和手动代理状态。
- **macOS**：打开“系统设置 → 网络”，选择当前网络，进入“详细信息 → 代理”。
- **Firefox**：在设置中查找代理设置，查看是否使用系统代理、手动配置或自动配置 URL。

先记录现有设置。使用单位管理的设备时，向管理员确认允许的配置。

## 3. 检查软件自身的网络设置

查看软件的官方帮助，确认它是否支持系统代理，以及是否提供独立代理选项。

如果需要填写代理地址和端口，请使用服务提供方或管理员给出的参数。注册页面的网址不能直接作为代理服务器地址。

## 4. 一次只调整一项

在允许调整的个人设备上，每次只更改一项设置，保存后重新打开软件并重试。

如果没有改善，恢复原设置。仍然连接失败时，可以向客服提供错误提示、发生时间和已尝试的步骤。分享日志前记得移除账号和令牌等敏感信息。

## 了解 Connectigo

如需了解 Connectigo，可通过邀请注册链接查看注册页面。客户端支持情况和配置方式以服务方说明为准。

👉 [Connectigo 邀请注册链接](https://vpn005.connectigo.net/#/register?code=vqOU3uxP)

## 参考资料

- [Microsoft Windows 代理设置](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/use-a-proxy-server-in-windows)
- [Apple Mac 代理设置](https://support.apple.com/en-ie/guide/mac-help/mchlp2591/27/mac/27)
- [Mozilla Firefox 连接设置](https://support.mozilla.org/en-US/kb/connection-settings-firefox)
