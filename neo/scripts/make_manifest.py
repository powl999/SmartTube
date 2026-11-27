#!/usr/bin/env python3
"""Writes the NeoTube update manifest (format of SharedModules/appupdatechecker2).

usage: make_manifest.py <out.json> <versionName> <versionCode> <release_base_url> [upstream_manifest.json]
"""
import json, sys

out, vname, vcode, base = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].rstrip("/")
upstream = sys.argv[5] if len(sys.argv) > 5 else None

changelog = []
if upstream:
    try:
        data = json.load(open(upstream, encoding="utf-8"))
        up_name = vname.split("-neo")[0]
        changelog = list(data.get(up_name, {}).get("changelog", []))
    except Exception as e:  # upstream changelog is optional
        print("warn: upstream changelog unavailable:", e, file=sys.stderr)
changelog.append("NeoTube " + vname + " (based on SmartTube " + vname.split("-neo")[0] + ")")

manifest = {
    "package": {
        "downloadUrlList": [base + "/neotube_armeabi-v7a.apk"],
        "downloadUrlList_armeabi-v7a": [base + "/neotube_armeabi-v7a.apk"],
        "downloadUrlList_arm64-v8a": [base + "/neotube_arm64-v8a.apk"],
        "downloadUrlList_x86": [base + "/neotube_x86.apk"],
    },
    vname: {"versionCode": vcode, "changelog": changelog},
}
with open(out, "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
print(json.dumps(manifest, ensure_ascii=False, indent=2))
