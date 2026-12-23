#!/usr/bin/env python3
"""Import only the two LuCI views, menus, ACLs and Simplified Chinese catalogs."""
import json
from pathlib import Path
import subprocess
import sys

from upstream import ROOT


def collect(source, service):
    name = f"luci-app-{service}"
    base = Path("applications") / name
    files = [
        f"htdocs/luci-static/resources/view/{service}.js",
        f"po/zh_Hans/{service}.po",
        f"root/usr/share/luci/menu.d/{name}.json",
        f"root/usr/share/rpcd/acl.d/{name}.json",
    ]
    result = {}
    for path in files:
        raw = subprocess.check_output(["git", "-C", source, "show", f"HEAD:{base.as_posix()}/{path}"])
        text = raw.decode("utf-8")
        if path.endswith(".js"):
            # Existing init sections without enabled run by default. New installs set 0.
            start = text.index("const startupConf = [")
            end = text.index("}],", start)
            flag = text[start:end]
            if "'enabled'" not in flag or "default: '0'" not in flag:
                raise ValueError(f"Review changed startup switch in {name}")
            text = text[:start] + flag.replace("default: '0'", "default: '1'") + text[end:]
        elif path.endswith(".json"):
            json.loads(text)
        result[ROOT / name / path] = text
    return result


def sync(source):
    files = {}
    for service in ("frpc", "frps"):
        files.update(collect(source, service))
    changed = [p for p, text in files.items() if not p.exists() or p.read_bytes() != text.encode()]
    if not changed:
        print("LuCI pages already current")
        return
    revision = subprocess.check_output(["git", "-C", source, "rev-parse", "HEAD"], text=True).strip()
    for path in changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(files[path], encoding="utf-8", newline="\n")
    (ROOT / "scripts/luci-revision").write_text(revision + "\n", newline="\n")
    print(f"Updated {len(changed)} LuCI files from immortalwrt/luci@{revision}")


if __name__ == "__main__":
    sync(sys.argv[1])
