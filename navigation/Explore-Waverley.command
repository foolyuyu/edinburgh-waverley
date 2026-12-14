#!/bin/zsh
# User-launched, session-only tools. Expect the model and Waverley.py beside this file.
set -eu
cd "${0:A:h}"
for file in Waverley.blend Waverley.py; do
  if [[ ! -f "$PWD/$file" ]]; then
    print "请把 $file 和此启动器放进同一个文件夹。"
    exit 1
  fi
done
for app in "$PWD/../work/bin/Blender.app" "$PWD/Blender.app" /Applications/Blender.app "$HOME/Applications/Blender.app"; do
  if [[ -x "$app/Contents/MacOS/Blender" ]]; then
    print '请在三维视口按 N，打开 Waverley 侧栏。面板只在本次 Blender 进程内生效。'
    exec /usr/bin/open -n -a "$app" --args --factory-startup --disable-autoexec "$PWD/Waverley.blend" --python "$PWD/Waverley.py"
  fi
done
print '请用 Blender 4.5 LTS 打开 Waverley.blend，然后从文本编辑器运行 Waverley.py。'
exit 1
