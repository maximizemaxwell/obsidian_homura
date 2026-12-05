#!/usr/bin/env bash
set -euo pipefail

if (( $# != 1 )) || [[ ! -d "$1" ]]; then
  printf 'Usage: %s /path/to/existing/vault\n' "$0" >&2
  exit 2
fi

project=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
vault=$(cd -- "$1" && pwd -P)
config="$vault/.obsidian"
themes="$config/themes"
target="$themes/Homura"
files=(theme.css manifest.json)

for directory in "$config" "$themes" "$target"; do
  if [[ -L "$directory" || ( -e "$directory" && ! -d "$directory" ) ]]; then
    printf 'Expected a real directory at %s\n' "$directory" >&2
    exit 1
  fi
done

for file in "${files[@]}"; do
  if [[ ! -s "$project/$file" ]]; then
    printf 'Missing %s. Run scripts/build.sh before installing.\n' "$file" >&2
    exit 1
  fi
  if [[ -L "$target/$file" || ( -e "$target/$file" && ! -f "$target/$file" ) ]]; then
    printf 'Expected a regular file at %s\n' "$target/$file" >&2
    exit 1
  fi
done

mkdir -p -- "$target"
# Serialize concurrent installs without adding a lock file to the theme.
exec 9<"$target"
flock -x 9
staging=$(mktemp -d -- "$target/.install.XXXXXX")
trap 'rm -f -- "$staging/theme.css" "$staging/manifest.json"; rmdir -- "$staging"' EXIT

for file in "${files[@]}"; do
  install -m 0644 -- "$project/$file" "$staging/$file"
done

for file in "${files[@]}"; do
  mv -fT -- "$staging/$file" "$target/$file"
done

printf 'Installed Homura in %s\n' "$target"
