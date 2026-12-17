#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
# Runs after image installation. Only patch the known 25.12 startup form.
frp_add_switch() {
	# shellcheck disable=SC3043
	local view="$1" field
	[ -f "$view" ] || return 0
	grep -Eq "['\"]enabled['\"]" "$view" && return 0
	grep -Eq "startupConf[[:space:]]*=[[:space:]]*\[" "$view" || return 0
	grep -Eq "form\.Flag,[[:space:]]*['\"]stdout['\"]" "$view" || return 0
	# Missing enabled means on for existing configurations, as in start_service.
	# New installations explicitly set enabled=0. Always persist an unchecked flag.
	field="[form.Flag,'enabled',_('Enable'),null,{default:'1',rmempty:false,retain:true,remove:function(id){return this.write(id,'0');}}],"
	sed -i "s/\(startupConf[[:space:]]*=[[:space:]]*\[\)/\1$field/" "$view"
}

frp_add_switch /www/luci-static/resources/view/@SERVICE@.js
