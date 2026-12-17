# SPDX-License-Identifier: Apache-2.0
include $(TOPDIR)/rules.mk

PKG_NAME:=frp
PKG_VERSION:=0.72.1
PKG_RELEASE:=2

PKG_SOURCE:=$(PKG_NAME)-$(PKG_VERSION).tar.gz
PKG_SOURCE_URL:=https://codeload.github.com/fatedier/frp/tar.gz/v$(PKG_VERSION)?
PKG_HASH:=9fcf620b4c56e2e6d5249ac771aa663cd41008c0de0dc63dbc24a3f891a48de1

PKG_MAINTAINER:=itwxf0818
PKG_LICENSE:=Apache-2.0
PKG_LICENSE_FILES:=LICENSE
PKG_BUILD_DEPENDS:=golang/host node/host
PKG_BUILD_PARALLEL:=1
PKG_BUILD_FLAGS:=no-mips16

GO_PKG:=github.com/fatedier/frp
GO_PKG_BUILD_PKG:=github.com/fatedier/frp/cmd/frpc github.com/fatedier/frp/cmd/frps
GO_PKG_TAGS:=frpc,frps
GO_PKG_INSTALL_EXTRA:=^\./web/frpc/dist/ ^\./web/frps/dist/
GO_PKG_LDFLAGS:=-s -w
GO_PKG_LDFLAGS_X:=github.com/fatedier/frp/pkg/util/version.version=$(PKG_VERSION)

include $(INCLUDE_DIR)/package.mk
# Absolute feed path works both as a separate feed and under package/frp.
include $(TOPDIR)/feeds/packages/lang/golang/golang-package.mk

# Build with the SDK's host Node before the Go helper stages the embed inputs.
FRP_NPM:=PATH="$(STAGING_DIR_HOSTPKG)/bin:$(PATH)" "$(STAGING_DIR_HOSTPKG)/bin/npm"

define Build/Configure
	cd "$(PKG_BUILD_DIR)/web" && $(FRP_NPM) ci --no-audit --no-fund && \
		$(FRP_NPM) run build --workspace frps && \
		$(FRP_NPM) run build --workspace frpc
	test -s "$(PKG_BUILD_DIR)/web/frps/dist/index.html"
	test -s "$(PKG_BUILD_DIR)/web/frpc/dist/index.html"
	$(call GoPackage/Build/Configure)
endef

define Package/frp/default
  SECTION:=net
  CATEGORY:=Network
  SUBMENU:=Web Servers/Proxies
  URL:=https://github.com/fatedier/frp
  DEPENDS:=$(GO_ARCH_DEPENDS) +ca-bundle
endef

define Package/frpc
  $(call Package/frp/default)
  USERID:=frpc:frpc
  TITLE:=FRP client (UCI/INI/TOML, with web assets)
endef

define Package/frps
  $(call Package/frp/default)
  USERID:=frps:frps
  TITLE:=FRP server (UCI/INI/TOML, with Dashboard)
endef

define Package/frpc/description
  Fast reverse proxy client. Legacy UCI, native INI/TOML configuration and procd supervision.
  Services are disabled until explicitly configured and enabled via UCI.
endef

define Package/frps/description
  Fast reverse proxy server. Legacy UCI, native INI/TOML configuration and procd supervision.
  Services are disabled until explicitly configured and enabled via UCI.
endef

define Package/frpc/conffiles
/etc/config/frpc
/etc/frp/frpc.toml
/etc/frp/frpc.ini
/etc/frp/frpc.d/
endef

define Package/frps/conffiles
/etc/config/frps
/etc/frp/frps.toml
/etc/frp/frps.ini
/etc/frp/frps.d/
endef

define Package/frp/install
	$(INSTALL_DIR) $(1)/usr/bin $(1)/etc/init.d $(1)/etc/config $(1)/etc/frp/$(2).d $(1)/usr/libexec
	$(INSTALL_BIN) $(GO_PKG_BUILD_BIN_DIR)/$(2) $(1)/usr/bin/$(2)
	$(INSTALL_DATA) ./files/$(2)-master.sh $(1)/usr/libexec/$(2)-master.sh
	$(INSTALL_DATA) ./files/frp-service.sh $(1)/usr/libexec/$(2)-service.sh
	$(INSTALL_BIN) ./files/$(2).init $(1)/etc/init.d/$(2)
	$(INSTALL_DIR) $(1)/etc/uci-defaults
	$(INSTALL_BIN) ./files/luci-switch.sh $(1)/etc/uci-defaults/99-$(2)-luci-switch
	$(SED) 's/@SERVICE@/$(2)/g' $(1)/etc/uci-defaults/99-$(2)-luci-switch
	$(INSTALL_CONF) ./files/$(2).config $(1)/etc/config/$(2)
	$(INSTALL_CONF) ./files/$(2).toml $(1)/etc/frp/$(2).toml
endef

define Package/frpc/install
	$(call Package/frp/install,$(1),frpc)
endef

define Package/frps/install
	$(call Package/frp/install,$(1),frps)
endef

$(eval $(call GoBinPackage,frpc))
$(eval $(call GoBinPackage,frps))
$(eval $(call BuildPackage,frpc))
$(eval $(call BuildPackage,frps))
