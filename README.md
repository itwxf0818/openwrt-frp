# FRP for ImmortalWrt / OpenWrt

[![Build and validate](https://github.com/itwxf0818/openwrt-frp/actions/workflows/build.yml/badge.svg)](https://github.com/itwxf0818/openwrt-frp/actions/workflows/build.yml)
[![最新发布版本](https://img.shields.io/github/v/release/itwxf0818/openwrt-frp?label=FRP&color=blue)](https://github.com/itwxf0818/openwrt-frp/releases/latest)

用于编译固件时更新内置的 `frpc` / `frps`，自动跟踪 [FRP 官方稳定版](https://github.com/fatedier/frp/releases/latest)。

同一源提供 ImmortalWrt master 的新版 LuCI 客户端、服务端和简体中文翻译。支持 TOML，保留 INI 兼容模式。

已验证 ImmortalWrt 25.12-SNAPSHOT x86/64 实机升级，服务端显示 FRPC **在线**。[验证范围](docs/VALIDATION.md)

## 使用

在固件源码根目录操作。

**1. 添加源**

在 `feeds.conf.default` 中，把这一行放在官方 `packages` 和 `luci` 源之前；如果使用 `feeds.conf`，则修改该文件。

```text
src-git frp_custom https://github.com/itwxf0818/openwrt-frp.git;main
```

**2. 更新 feeds**

```sh
./scripts/feeds update -a
./scripts/feeds install -a
```

已有编译目录首次切换新版页面时执行一次（包括之前已使用本源的用户），保留原编译选项：

```sh
bash ./feeds/frp_custom/scripts/install-feed.sh
```

**3. 照常编译固件**

已选 `luci-app-frpc` 或 `luci-app-frps` 的可直接编译。首次使用在 LuCI → Applications 选择对应插件，中文界面选择简体中文。后续更新 feeds 即可获取本源的新版本。

## 配置

在 FRP 客户端或服务器的「启动设置」中勾选「启用」，保存并应用。首次使用请先填写实际地址和令牌。新装默认关闭，旧配置未设置启用项时沿用原来的开启行为。

新版页面位于「服务 → frp」，客户端与服务端可分别启用。新装默认关闭。旧配置未设置 `enabled` 时按原启动脚本显示为开启，已有的开关值优先。升级前备份配置，旧 INI 附加配置参见[配置说明](docs/CONFIGURATION.md)。

新版页面随源码 feed 编译。Releases 的 frpc / frps 安装包只提供程序，单独升级程序不会替换页面。

## 安装包下载

[Releases](https://github.com/itwxf0818/openwrt-frp/releases) 按 `v上游版本-软件包修订` 命名，例如 `v0.71.0-3`。旧的 `v0.71.0-r3` 保留为历史源码发布。

安装包使用 **ImmortalWrt 25.12.2 SDK** 构建，提供 x86_64 的 frpc / frps：

| 软件包架构 | 构建目标 |
| --- | --- |
| `x86_64` | x86/64 |

文件名示例：`frpc_0.71.0-r3_x86_64.apk`。先在设备执行 `apk --print-arch` 核对软件包架构，同时确认固件系列匹配。APK 不能用于 opkg/IPK 系统；不要改后缀或强制安装。其他固件继续通过 feed 编译。

升级前备份配置，并阅读[旧 LuCI / INI 配置说明](docs/CONFIGURATION.md)。新装默认关闭，需先配置。安装包由 SDK 构建验证；目前实机反馈覆盖 x86_64。每次发布附 `SHA256SUMS` 与构建来源记录。

直接安装示例（ImmortalWrt 25.12.2、x86_64）：从同一 Release 下载客户端 APK、`frp_x86_64.pem` 公钥及 `SHA256SUMS`。核对所下载文件的 SHA256 并确认信任本项目后，将文件上传到路由器，在所在目录执行：

```sh
cp frp_x86_64.pem /etc/apk/keys/
apk add ./frpc_0.71.0-r3_x86_64.apk
```

文件名随版本变化。服务端对应 `frps`；不要跳过依赖或签名检查。

## 自动更新

每天北京时间 **07:00** 检查 FRP 正式版和 [ImmortalWrt LuCI](https://github.com/immortalwrt/luci/tree/master/applications) 的两个 FRP 插件。仅页面、菜单、权限或简体中文翻译变化时，验证后只更新 feed，保留 FRP 发布版本。[LuCI 来源提交](scripts/luci-revision)。发现 FRP 新版后，更新版本和源码校验值，测试及两组 ImmortalWrt x86/64 SDK 构建全部通过后自动提交，并发布到 [Releases](https://github.com/itwxf0818/openwrt-frp/releases)，例如 `v0.71.1-1`。

通常在下次定时检查后，加上构建时间完成更新；GitHub 调度或下载可能延迟。验证失败时不提交、不发布。也可在 Actions → Update FRP → Run workflow 手动检查。Releases 提供源码及通过验证的安装包；路由器不会自动升级。

若提交成功但 Release 发布失败，可在对应运行页面选择 Re-run failed jobs 重试；默认分支已发生其他变更时会停止，需人工核对。

[构建状态](https://github.com/itwxf0818/openwrt-frp/actions) · [验证记录](docs/VALIDATION.md) · [源码与兼容基准](docs/SOURCES.md)
