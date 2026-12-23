# FRP for ImmortalWrt / OpenWrt

[![Build and validate](https://github.com/itwxf0818/openwrt-frp/actions/workflows/build.yml/badge.svg)](https://github.com/itwxf0818/openwrt-frp/actions/workflows/build.yml)
[![最新发布版本](https://img.shields.io/github/v/release/itwxf0818/openwrt-frp?label=FRP&color=blue)](https://github.com/itwxf0818/openwrt-frp/releases/latest)

一个 feed 同时提供 **frpc、frps 和新版中文 LuCI**。编译 ImmortalWrt 25.12 时，可单独使用来自 ImmortalWrt master 的 FRP 页面，保留固件其余 LuCI 插件的原有分支。

客户端和服务端都有独立的「启用服务」开关。默认使用 TOML，旧 INI 配置可通过[兼容模式](docs/CONFIGURATION.md)继续使用。

## 编译固件

**1. 添加源**　已添加 `frp_custom` 的用户从第 2 步开始。

在固件源码根目录编辑 `feeds.conf.default`（若已有 `feeds.conf`，请编辑该文件），将下面这行放在官方 `packages` 和 `luci` 源之前，保留这两个源。

```text
src-git frp_custom https://github.com/itwxf0818/openwrt-frp.git;main
```

**2. 更新 feeds**

```sh
./scripts/feeds update -a
./scripts/feeds install -a
```

**已有编译目录首次切换新版 LuCI** 时，再执行一次下面的命令。即使之前已用本源编译 FRP，也需要这一步。脚本会切换程序和页面的来源，并保留原有编译选项。

```sh
bash ./feeds/frp_custom/scripts/install-feed.sh
```

**3. 编译固件**　已选好插件的用户按原流程编译即可。首次使用时，在 `make menuconfig` 的 **LuCI → Applications** 中按需选择 `luci-app-frpc`（客户端）或 `luci-app-frps`（服务端），并在 **LuCI → Translations** 中选择简体中文。

## 启用服务

进入 **服务 → frp → 客户端或服务器**，填写地址、端口和认证信息，再到 **启动设置 → 启用服务** 勾选并保存应用。

新装默认关闭。升级时沿用已保存的开关状态。旧版 `init` 配置缺少 `enabled` 字段时，页面和启动脚本均按开启处理。升级前请备份配置。

## 安装包下载

[最新 Release](https://github.com/itwxf0818/openwrt-frp/releases/latest) 提供用 ImmortalWrt 25.12.2 SDK 构建的 x86_64 客户端和服务端 APK。**要使用完整新版 LuCI，请按上面的步骤编译固件。** 单独安装程序 APK 会沿用设备上的 LuCI 页面。

<details>
<summary>在 ImmortalWrt 25.12.2 x86_64 上安装 APK</summary>

先用 `apk --print-arch` 确认架构。下载同一 Release 中需要的 APK、`frp_x86_64.pem` 和 `SHA256SUMS`，核对文件校验值并确认信任签名公钥。将文件上传至路由器的空目录，在该目录执行以下命令。客户端示例如下，安装服务端时将 `frpc_` 换成 `frps_`。

```sh
cp frp_x86_64.pem /etc/apk/keys/
apk add ./frpc_*_x86_64.apk
```

</details>

## 自动更新

GitHub Actions 计划每天北京时间 **07:00** 检查两个上游，实际运行时间可能延迟。更新通过测试和两套 SDK 构建验证后自动提交。

- [FRP 官方稳定版](https://github.com/fatedier/frp/releases/latest) 更新时，同步版本和校验值，并发布程序安装包。
- [ImmortalWrt LuCI](https://github.com/immortalwrt/luci/tree/master/applications) 单独更新时，同步 FRP 页面、菜单、权限和简体中文翻译。更新随 feed 提供，FRP 版本号保持原值。

[手动检查更新](https://github.com/itwxf0818/openwrt-frp/actions/workflows/update-frp.yml) · [配置说明](docs/CONFIGURATION.md) · [验证记录](docs/VALIDATION.md) · [源码来源](docs/SOURCES.md)
