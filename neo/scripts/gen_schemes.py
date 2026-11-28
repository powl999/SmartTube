#!/usr/bin/env python3
"""Generates neo/res/values/neo_schemes.xml + scheme names (en/de).

The app has 8 colour-scheme slots (MainUIData.initColorSchemes, upstream code). We keep
the slots and their style names, but restyle every slot as a NeoTube variant – purely via
resources, so upstream merges stay conflict-free.

The 4 base styles (App.Theme.Leanback.Player/Browse/GuidedStep/Preferences.Base) are read
from the CURRENT upstream styles.xml and only extended, so upstream changes to them are
picked up automatically (CI runs this script before every build).

To tweak colours: edit PALETTES / SLOTS below, run this script, rebuild.
"""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
UPSTREAM_STYLES = os.path.join(ROOT, "smarttubetv/src/main/res/values/styles.xml")
OUT = os.path.join(ROOT, "neo/res/values/neo_schemes.xml")
OUT_NAMES = os.path.join(ROOT, "neo/res/values/neo_scheme_names.xml")
OUT_NAMES_DE = os.path.join(ROOT, "neo/res/values-de/neo_scheme_names.xml")

# Backgrounds
NAVY = dict(bg="#0B0F17", surface="#121827", card="#171E2E")
OLED = dict(bg="#000000", surface="#0B0B0E", card="#141418")

# Accents: accent = bright highlight (seek bar, spinner, search button, checkboxes)
#          focus  = fill of focused cards/buttons (darker, white text stays readable)
#          light  = secondary highlight (active player icons)
ACCENTS = {
    "blue":   dict(accent="#4F7DFF", focus="#3A63E8", light="#8FA8FF"),
    "teal":   dict(accent="#2DD4BF", focus="#0F8F84", light="#8BEADF"),
    "coral":  dict(accent="#FF5A6E", focus="#D63A52", light="#FF9AA7"),
    "violet": dict(accent="#A27BFF", focus="#7346E0", light="#C9B3FF"),
    "silver": dict(accent="#8A96AE", focus="#3A4457", light="#D5DBE6"),
}

# slot index -> (player style, browse style, prefs style or None, accent, background, en, de)
# Style names MUST match MainUIData.initColorSchemes() (upstream). None = base style.
SLOTS = [
    ("App.Theme.Leanback.Player", "App.Theme.Leanback.Browse", None, "teal", NAVY,
     "Neo Teal", "Neo Türkis"),
    ("App.Theme.DarkGrey.Player", "App.Theme.DarkGrey.Browse", "App.Theme.DarkGrey.Preferences", "blue", NAVY,
     "NeoTube Blue (default)", "NeoTube Blau (Standard)"),
    ("App.Theme.Red.Player", "App.Theme.Red.Browse", "App.Theme.Red.Preferences", "coral", NAVY,
     "Neo Coral", "Neo Koralle"),
    ("App.Theme.DarkGrey.OLED.Player", "App.Theme.DarkGrey.OLED.Browse", None, "blue", OLED,
     "Neo Blue (OLED black)", "Neo Blau (OLED-Schwarz)"),
    ("App.Theme.Leanback.OLED.Player", "App.Theme.Leanback.OLED.Browse", None, "teal", OLED,
     "Neo Teal (OLED black)", "Neo Türkis (OLED-Schwarz)"),
    ("App.Theme.DarkGrey2.OLED.Player", "App.Theme.DarkGrey2.OLED.Browse", None, "silver", NAVY,
     "Neo Silver", "Neo Silber"),
    ("App.Theme.Leanback.Blue.Player", "App.Theme.Leanback.Blue.Browse", "App.Theme.Leanback.Blue.Preferences", "violet", NAVY,
     "Neo Violet", "Neo Violett"),
    ("App.Theme.Leanback.Blue.OLED.Player", "App.Theme.Leanback.Blue.OLED.Browse", None, "violet", OLED,
     "Neo Violet (OLED black)", "Neo Violett (OLED-Schwarz)"),
]
NAME_KEYS = ["color_scheme_teal", "color_scheme_dark_grey", "color_scheme_red", "color_scheme_dark_grey_oled",
             "color_scheme_teal_oled", "color_scheme_dark_grey_monochrome", "color_scheme_dark_blue",
             "color_scheme_dark_blue_oled"]

# Parents of non-base styles, exactly as upstream declares them
PARENTS = {
    "App.Theme.DarkGrey.Player": "App.Theme.Leanback.Player",
    "App.Theme.DarkGrey.Browse": "App.Theme.Leanback.Browse",
    "App.Theme.DarkGrey.Preferences": "App.Theme.Leanback.Preferences",
    "App.Theme.DarkGrey.GuidedStep": "App.Theme.Leanback.GuidedStep",
    "App.Theme.Red.Player": "App.Theme.Leanback.Player",
    "App.Theme.Red.Browse": "App.Theme.Leanback.Browse",
    "App.Theme.Red.Preferences": "App.Theme.Leanback.Preferences",
    "App.Theme.Red.GuidedStep": "App.Theme.Leanback.GuidedStep",
    "App.Theme.DarkGrey.OLED.Browse": "App.Theme.DarkGrey.Browse",
    "App.Theme.DarkGrey.OLED.Player": "App.Theme.DarkGrey.Player",
    "App.Theme.Leanback.OLED.Browse": "App.Theme.Leanback.Browse",
    "App.Theme.Leanback.OLED.Player": "App.Theme.Leanback.Player",
    "App.Theme.DarkGrey2.OLED.Browse": "App.Theme.DarkGrey.OLED.Browse",
    "App.Theme.DarkGrey2.OLED.Player": "App.Theme.DarkGrey.OLED.Player",
    "App.Theme.Leanback.Blue.Browse": "App.Theme.Leanback.Browse",
    "App.Theme.Leanback.Blue.Player": "App.Theme.Leanback.Player",
    "App.Theme.Leanback.Blue.Preferences": "App.Theme.Leanback.Preferences",
    "App.Theme.Leanback.Blue.OLED.Browse": "App.Theme.Leanback.Blue.Browse",
    "App.Theme.Leanback.Blue.OLED.Player": "App.Theme.Leanback.Blue.Player",
}


def item(name, value, api21=False):
    t = ' tools:targetApi="21"' if api21 else ""
    return f'        <item name="{name}"{t}>{value}</item>'


def player_items(a, b):
    return [
        item("shelfBackground", "@color/neo_bg_" + ("oled" if b is OLED else "navy")),
        item("cardDefaultBackground", "@color/neo_card_" + ("oled" if b is OLED else "navy")),
        item("cardSelectedBackground", "@color/neo_focus_" + a_key(a)),
        item("cardProgressStyle", "@style/Neo.CardProgress"),
        item("playbackProgressPrimaryColor", "@color/neo_accent_" + a_key(a)),
        item("playbackProgressSecondaryColor", "@color/neo_buffer"),
        item("playbackControlsIconHighlightColor", "@color/neo_light_" + a_key(a)),
        item("neoFocusColor", "@color/neo_focus_" + a_key(a)),
        item("android:colorAccent", "@color/neo_accent_" + a_key(a), True),
    ]


def browse_items(a, b):
    return [
        item("android:windowBackground", "@color/neo_bg_" + ("oled" if b is OLED else "navy")),
        item("brandColor", "@color/neo_surface_" + ("oled" if b is OLED else "navy")),
        item("brandAccentColor", "@color/neo_accent_" + a_key(a)),
        item("shelfBackground", "@color/neo_bg_" + ("oled" if b is OLED else "navy")),
        item("cardDefaultBackground", "@color/neo_card_" + ("oled" if b is OLED else "navy")),
        item("cardSelectedBackground", "@color/neo_focus_" + a_key(a)),
        item("cardProgressStyle", "@style/Neo.CardProgress"),
        item("appLogo", "@mipmap/app_logo_semi_red"),
        item("neoFocusColor", "@color/neo_focus_" + a_key(a)),
        item("android:buttonStyle", "@style/Neo.Button"),
        item("android:colorAccent", "@color/neo_accent_" + a_key(a), True),
    ]


def prefs_items(a):
    return [
        item("android:colorPrimary", "@color/neo_surface_navy", True),
        item("android:colorAccent", "@color/neo_accent_" + a_key(a), True),
        item("neoFocusColor", "@color/neo_focus_" + a_key(a)),
        item("android:selectableItemBackground", "@drawable/neo_list_item_bg"),
    ]


def a_key(a):
    return next(k for k, v in ACCENTS.items() if v is a)


def base_style(src, name, extra, drop_animation=True):
    m = re.search(r'<style name="%s"( parent="[^"]*")?>(.*?)</style>' % re.escape(name), src, re.S)
    if not m:
        sys.exit("base style not found upstream: " + name)
    body = m.group(2)
    names = {re.search(r'name="([^"]+)"', e).group(1) for e in extra}
    if drop_animation:
        names.add("android:windowAnimationStyle")
    kept = []
    for line in body.splitlines():
        mm = re.search(r'<item[^>]*name="([^"]+)"', line)
        if mm and mm.group(1) in names:
            continue
        if line.strip():
            kept.append(line.rstrip())
    return (f'    <style name="{name}"{m.group(1) or ""}>\n' + "\n".join(kept) + "\n" + "\n".join(extra)
            + "\n    </style>")


def style(name, items):
    return f'    <style name="{name}" parent="{PARENTS[name]}">\n' + "\n".join(items) + "\n    </style>"


def main():
    src = open(UPSTREAM_STYLES, encoding="utf-8").read()
    teal, blue = ACCENTS["teal"], ACCENTS["blue"]
    anim_activity = item("android:windowAnimationStyle", "@style/Neo.Animation.Activity")
    anim_panel = item("android:windowAnimationStyle", "@style/Neo.Animation.Panel")

    out = ['<?xml version="1.0" encoding="utf-8"?>',
           "<!-- GENERATED by neo/scripts/gen_schemes.py - edit the script, not this file. -->",
           "<!-- NOTE: colour attrs must be @color references - app code calls getColor(resourceId). -->",
           '<resources xmlns:tools="http://schemas.android.com/tools">']

    # Colours per palette
    for k, a in ACCENTS.items():
        out.append(f'    <color name="neo_accent_{k}">{a["accent"]}</color>')
        out.append(f'    <color name="neo_focus_{k}">{a["focus"]}</color>')
        out.append(f'    <color name="neo_light_{k}">{a["light"]}</color>')
    out.append('    <color name="neo_buffer">#70FFFFFF</color>')
    for k, b in (("navy", NAVY), ("oled", OLED)):
        for part in ("bg", "surface", "card"):
            out.append(f'    <color name="neo_{part}_{k}">{b[part]}</color>')

    # Base styles (slot 0 = teal) – upstream body + Neo items
    out.append(base_style(src, "App.Theme.Leanback.Player", player_items(teal, NAVY) + [anim_activity]))
    out.append(base_style(src, "App.Theme.Leanback.Browse", browse_items(teal, NAVY) + [anim_activity]))
    out.append(base_style(src, "App.Theme.Leanback.GuidedStep", [
        item("android:windowBackground", "@color/neo_bg_navy"),
        item("shelfBackground", "@color/neo_bg_navy"),
        item("neoFocusColor", "@color/neo_focus_teal"),
        item("android:colorAccent", "@color/neo_accent_teal", True), anim_activity]))
    out.append(base_style(src, "App.Theme.Leanback.Preferences.Base", prefs_items(teal) + [anim_panel]))

    for i, (pl, br, pr, acc, bgset, en, de) in enumerate(SLOTS):
        if i == 0:
            continue
        a = ACCENTS[acc]
        out.append(f"    <!-- slot {i}: {en} -->")
        out.append(style(pl, player_items(a, bgset)))
        out.append(style(br, browse_items(a, bgset)))
        if pr:
            out.append(style(pr, prefs_items(a)))

    for gs, acc in (("App.Theme.DarkGrey.GuidedStep", "blue"), ("App.Theme.Red.GuidedStep", "coral")):
        a = ACCENTS[acc]
        out.append(style(gs, [item("android:windowBackground", "@color/neo_bg_navy"),
                              item("shelfBackground", "@color/neo_bg_navy"),
                              item("neoFocusColor", "@color/neo_focus_" + a_key(a)),
                              item("android:colorAccent", "@color/neo_accent_" + a_key(a), True)]))
    out.append("</resources>\n")
    open(OUT, "w", encoding="utf-8").write("\n".join(out))

    for path, idx in ((OUT_NAMES, 5), (OUT_NAMES_DE, 6)):
        lines = ['<?xml version="1.0" encoding="utf-8"?>',
                 "<!-- GENERATED by neo/scripts/gen_schemes.py -->", "<resources>"]
        for key, slot in zip(NAME_KEYS, SLOTS):
            lines.append(f'    <string name="{key}">{slot[idx]}</string>')
        lines.append("</resources>\n")
        open(path, "w", encoding="utf-8").write("\n".join(lines))
    print("generated", OUT)


if __name__ == "__main__":
    main()
