#!/usr/bin/env bash
# tools/make_test_copy.sh <name> [git-rev]
# Build a throwaway game copy in /tmp/amon-ra-test/<name> with its own DOSBox-X config, so a suspect
# patch set can be boot-tested (or bisected) without touching LB2/. With [git-rev], the .SCR/.HEP files
# come from that commit instead of the working tree. Prints the command that boots the copy.
set -euo pipefail
name=${1:?usage: make_test_copy.sh <name> [git-rev]}
case "$name" in
  ""|*/*|*..*|-*)
    echo "error: invalid copy name '$name' (must be a single folder name)" >&2
    exit 2
    ;;
esac
rev=${2:-}
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
dest="/tmp/amon-ra-test/$name"
rm -rf "$dest"; mkdir -p "$dest/LB2"
# Copy game files without LB2/src, LB2/archive, or release zips.
for item in "$root/LB2"/*; do
  base="$(basename "$item")"
  case "$base" in
    src|archive|*.zip|*.ZIP) continue ;;
  esac
  cp -r "$item" "$dest/LB2/$base"
done
if [ -n "$rev" ]; then
  rm -f "$dest"/LB2/[0-9]*.[sS][cC][rR] "$dest"/LB2/[0-9]*.[hH][eE][pP]
  # Keep Sierra's retail patches (some are untracked since fa0e1ed: 13.HEP, 720.SCR, 720.HEP).
  if [ -d "$root/LB2_vanilla" ]; then
    for f in "$root"/LB2_vanilla/[0-9]*.[sS][cC][rR] "$root"/LB2_vanilla/[0-9]*.[hH][eE][pP]; do
      [ -f "$f" ] || continue
      cp "$f" "$dest/LB2/$(basename "$f" | tr a-z A-Z)"
    done
  fi
  # Older commits track lowercase names (D-037); write them uppercase, as tracked now (D-048).
  git -C "$root" ls-tree -r --name-only "$rev" LB2 | grep -iE '^LB2/[0-9]+\.(scr|hep)$' | while read -r f; do
    git -C "$root" show "$rev:$f" > "$dest/LB2/$(basename "$f" | tr a-z A-Z)"
  done
fi
sed "s#^mount c LB2#mount c $dest/LB2#" "$root/tools/dosbox-x.conf" > "$dest/dosbox-x.conf"
echo "Test copy: $dest/LB2 (edit or delete patches there freely)"
echo "Boot it:   dosbox-x -conf $dest/dosbox-x.conf"
