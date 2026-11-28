# NeoTube – redesigned SmartTube fork

Fork: https://github.com/powl999/SmartTube · Upstream: https://github.com/yuliskov/SmartTube

NeoTube = upstream SmartTube + a modern dark design ("Neo") + its own update channel.
Package `org.smarttube.neo`, app name **NeoTube** – installs side by side with the original SmartTube.

## Golden rule: keep upstream merges conflict-free
All fork-specific things live in `neo/`. Upstream files touched (keep this list tiny):

| File | Change |
|---|---|
| `smarttubetv/build.gradle` | last line: `apply from: "${rootDir}/neo/neo.gradle"` |
| `leanback-1.0.0/.../widget/SeekBar.java` | one line: seek bar track colour `0x38FFFFFF` |
| `.github/workflows/neotube.yml` | new file (release pipeline) |
| `CLAUDE.md` | new file (points here) |
| `.github/README.md` | new file: public NeoTube README (GitHub shows it instead of upstream's README.md) |

Everything else is done by **resource overriding**: `neo.gradle` adds `neo/res` to the
`release`/`debug` build-type source sets, which win over flavor, main and library resources
of the same name.

## What is where
- `neo/neo.gradle` – applicationId `org.smarttube.neo` (ststable flavor), versionCode
  `upstreamCode*10000 + NEO_BUILD`, versionName `x.y-neoN`, disables Firebase/Crashlytics tasks
  (upstream google-services.json doesn't know our package).
- `neo/res/values/neo_colors.xml` – palette + overrides (backgrounds, focused card = accent blue,
  search orb, player focus circle, dialogs, tooltips, error screens).
- `neo/scripts/gen_schemes.py` → `neo/res/values/neo_schemes.xml` + scheme names (en/de).
  **All 8 colour-scheme slots** of MainUIData are restyled as Neo variants (Teal, Blue = default slot 1,
  Coral, Blue OLED, Teal OLED, Silver, Violet, Violet OLED). The 4 base styles are read from the current
  upstream styles.xml and extended, so CI re-runs the generator before every build.
  Colour attrs MUST be `@color/...` references (PlaybackTransportRowPresenter calls getColor(resId)).
  Custom attr `neoFocusColor` (focus fill) is defined in every base theme; drawables in
  `neo/res/drawable-v21` use it / `?android:attr/colorAccent`, `neo/res/drawable` holds fixed-blue
  fallbacks for API < 21.
- `neo/res/values/neo_styles.xml` – global font (sans-serif instead of condensed), pill buttons,
  card progress style, animation styles (`Neo.Animation.Activity` fade+zoom, `Neo.Animation.Panel`
  settings panel slides in from the right; anims in `neo/res/anim`).
- Loading/buffering spinner: overrides `progress_large_holo` (from SharedModules/sharedutils, used by
  ProgressBarManager) with a two-comet ring in the scheme accent.
- Player button focus: overrides `lb_control_button_primary/secondary` (drawable-v21) with a solid
  `neoFocusColor` circle instead of the grey ripple.
- Known limitation: settings-grid tiles use the global `card_selected_background_white` (hard-coded in
  SettingsCardPresenter), so they stay blue in every scheme.
- `neo/res/values/neo_dimens.xml` – card corners/padding, seek bar thickness, sidebar text size.
  Don't change `grid_item_*_spacing`: card width is computed to fill whole columns (GridFragmentHelper).
- `neo/res/drawable/` – player gradients, card progress bar, buttons, settings list highlight.
- `neo/res/values/neo_app.xml` – app name, update URL, scheme name. `neo/res/xml/searchable.xml` –
  search provider authority for the new package.
- `neo/branding/*.svg` → `neo/scripts/make_assets.sh` → icon/banner/logo PNGs in `neo/res/mipmap-*`.

## Updates
`.github/workflows/neotube.yml` runs daily (and on pushes to `neo/**`): merges upstream master
**inside the runner only** (never pushed), builds `assembleStstableRelease` signed with
`NEO_KEYSTORE_B64` / `NEO_KEYSTORE_PASSWORD` (alias `neo`), and publishes release `neo-latest`
with `neotube_<abi>.apk` + `smarttube_neo.json`. The app's built-in updater reads that JSON.
It skips the build if neither upstream nor the fork changed (fingerprint in the release notes).

- Merge conflict → workflow fails (GitHub email), users stay on the last version. Fix: merge
  upstream locally (`git fetch upstream && git merge upstream/master`), resolve, push.
- `neo/scripts/upstream_guard.sh check` warns when upstream edits files whose resources Neo
  overrides. Review `neo/res`, then `neo/scripts/upstream_guard.sh update` and commit.

## Local
- Signing key: `.neo-secrets/` (git-excluded via `.git/info/exclude`, NOT in GitHub except as
  secrets). **Losing it = no more updates for installed apps.** Back it up.
- Android SDK: `~/Android/Sdk`. Build + install on the TV: `neo/scripts/install_tv.sh`.
- TV: Xiaomi Mi Box S (MIBOX4, Android 9, armeabi-v7a), ADB over network at 192.168.178.48:5555.
- Version codes: CI uses NEO_BUILD = run_number + 100; local test builds use NEO_BUILD < 100
  (e.g. `NEO_BUILD=5 neo/scripts/install_tv.sh`), so the next CI release always updates them.
