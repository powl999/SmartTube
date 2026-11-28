#!/usr/bin/env bash
# NeoTube overrides some upstream resources by name (see neo/res). If upstream edits the
# files those definitions come from, the Neo copy may be outdated. This script compares the
# current upstream files to the hashes recorded in neo/upstream-guard.txt.
#   upstream_guard.sh check   -> prints changed files, exit 0 always (warning only)
#   upstream_guard.sh update  -> re-record hashes after reviewing the changes
set -euo pipefail
cd "$(dirname "$0")/../.."
LIST=neo/upstream-guard.txt
FILES=(
  smarttubetv/src/main/res/values/styles.xml
  smarttubetv/src/main/res/values/colors.xml
  smarttubetv/src/main/res/drawable/player_background_controls.xml
  smarttubetv/src/main/res/drawable/player_background_suggestions.xml
  smarttubetv/src/main/res/drawable/progress_bar_red.xml
  smarttubetv/src/main/res/layout/leanback_preference_fragment.xml
  leanback-1.0.0/src/main/res/values/values.xml
  leanbackassistant/src/ststable/res/xml/searchable.xml
  common/src/ststable/res/values/update_urls.xml
  common/src/main/java/com/liskovsoft/smartyoutubetv2/common/prefs/MainUIData.java
  SharedModules/sharedutils/src/main/res/drawable/progress_large_holo.xml
  leanback-1.0.0/src/main/res/drawable-v21/lb_control_button_primary.xml
  smarttubetv/src/main/res/drawable-v21/lb_control_button_secondary.xml
  smarttubetv/src/main/java/com/liskovsoft/smartyoutubetv2/tv/ui/mod/leanback/playerglue/tweaks/PlaybackTransportRowPresenter.java
)
case "${1:-check}" in
  update)
    : > "$LIST"
    for f in "${FILES[@]}"; do sha256sum "$f" >> "$LIST"; done
    echo "recorded ${#FILES[@]} hashes in $LIST" ;;
  check)
    changed=$(sha256sum --quiet -c "$LIST" 2>/dev/null | sed 's/: FAILED.*//' || true)
    if [ -n "$changed" ]; then
      echo "Upstream changed files that NeoTube overrides (review neo/res, then run: neo/scripts/upstream_guard.sh update):"
      echo "$changed" | sed 's/^/  - /'
    else
      echo "upstream guard: ok"
    fi ;;
esac
