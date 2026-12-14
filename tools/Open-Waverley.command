#!/bin/zsh
# A Finder launcher for a copy of the .blend placed beside this file.
set -eu
cd "${0:A:h}"
FILE="$PWD/Waverley.blend"
if [[ ! -f "$FILE" ]]; then
  print '请把本启动器和 Waverley.blend 放在同一个文件夹中。'
  exit 1
fi
for app in "$PWD/../work/bin/Blender.app" "$PWD/Blender.app" /Applications/Blender.app "$HOME/Applications/Blender.app"; do
  if [[ -x "$app/Contents/MacOS/Blender" ]]; then
    exec /usr/bin/open -a "$app" "$FILE"
  fi
done
print '请用 Blender 4.5 LTS 或较新兼容版本打开 Waverley.blend。'
exit 1
