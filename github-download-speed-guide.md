# GitHub 下载速度慢、下载到一半失败怎么办？附断点续传教程

GitHub 网页可以正常打开，下载 Releases 里的安装包却只有几十 KB/s，甚至下载到一半就中断了？

尤其是下载几百 MB 的开源软件时，反复重新下载既浪费时间，也消耗流量。

可以试试以下方法。

## 1. 使用断点续传

打开项目的 Releases 页面，在 Assets 中找到需要下载的文件，右键复制下载链接。

打开终端，执行以下命令：

```bash
curl -fL -C - -o software.zip "文件下载链接"
```

将下载链接和文件名替换成实际内容。Windows PowerShell 用户将 `curl` 改为 `curl.exe`。

如果下载中断，在原目录重新执行相同命令。服务器支持断点续传时，就可以从上次中断的位置继续下载。

## 2. 对比不同网络的下载速度

使用同一个文件，分别测试以下网络环境：

- 家庭 Wi-Fi
- 手机热点
- 当前使用的代理节点
- 其他可用节点

保持设备和下载文件一致，观察下载速度以及是否频繁中断。

## 3. GitHub 下载适合什么样的节点？

如果你经常使用 GitHub、Docker Hub、Hugging Face 等平台，选择机场节点时，建议重点关注以下几点：

- 大文件持续下载速度
- 晚高峰连接稳定性
- 长时间传输是否容易中断
- 套餐流量是否满足日常需求

节点延迟低，并不代表实际下载速度一定快。建议直接使用自己经常下载的文件进行测试。

## 了解 Connectigo

如果你正在寻找适合自己的网络连接服务，不妨了解一下 Connectigo，点击下方链接即可注册。

👉 [立即注册 Connectigo](https://vpn005.connectigo.net/#/register?code=vqOU3uxP)

## 相关教程

- [手机热点能用，Wi-Fi 却连不上？](https://github.com/Luna3458/Connectigo-VPN/blob/main/wifi-hotspot-troubleshooting.md)
- [浏览器能联网，其他软件却连不上？](https://github.com/Luna3458/Connectigo-VPN/blob/main/app-proxy-settings-checklist.md)
