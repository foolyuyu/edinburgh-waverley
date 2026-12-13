# 雨后的方向感

导览从桥上开始。栏杆、石冠和南侧坡道都能用来辨认方位，转动全景以后仍然能通过地图找到自己。界面的形状取自桥面铸铁吊灯和圣吉尔斯石冠。

| 色名 | 值 | 用途 |
| --- | --- | --- |
| 桥灯黑 | #14262C | 视窗底部明暗过渡、地图文字 |
| 青釉 | #164D58 | 沿线定位、路线 A |
| 银雾 | #EDF1EF | 图纸与工具表面 |
| 灯芯 | #F9CB77 | 正在浏览的点位 |
| 铅灰 | #B1BCC0 | 街坊轮廓 |
| 石榴红 | #943E46 | 支路 B、指南针 |

英文地名使用 EB Garamond。选择系统中文字体，以简体宋体写小标题，黑体显示操作与注释。
最初考虑采用常驻侧栏。侧栏会把宽银幕的桥景裁掉，改为需要时展开的地图，地图下附实测轨迹和三条路的名称。
桌面端左对齐地名，右侧留给操作。全屏时可以隐藏所有文字。手机使用同样的构图，地名下方保留前后站操作。

```
   石冠  爱丁堡，雨后                             声音  地图  帮助  全屏

                   引向下一处的箭头                       指北

   Waverley Bridge
   威弗利桥                                      上一站  01/23  下一站
   一行观察提示
```

全景为模型现场渲染的等距柱状图，坐标原点与 Blender 工程一致。地图不使用网络底图。
将 HTML 文件保存在本地，直接打开。移动端如果只出现静态预览，请选用支持 WebGL 的浏览器。

## 编译独立导览

在构建场景之后，依次运行下列命令。将 BLENDER 指向 Blender 4.5 LTS 的可执行文件。使用脚本只发生在制片阶段。单个 HTML 可以离线拷贝及打开。

```sh
export WV_PANO="$PWD/build/panorama"
"$BLENDER" -b build/Waverley.blend --python-exit-code 1 -P tools/panorama.py
"$BLENDER" -b build/Waverley.blend --python-exit-code 1 -P tools/detail.py
python tools/soundscape.py --only atlas
python atlas/build.py build/panorama build/plates build/Edinburgh.html --sound build/sound
```

渲染时可用 `WV_SELECT=1,8,11` 单独更新部分站点，设置 `WV_FORCE=1` 覆盖对应文件。这里使用的是导览序号。它和时间轴帧号的对应关系在 `tools/panorama.py`。分辨率和每像素最大采样数用 `WV_WIDTH` 与 `WV_SPP` 调整。对暂缺站点的预览用 `--draft`，制作小样用 `--light`。

每个站位用一个全景和一个同光心透视镜头。程序把两张图投在同一条视线上，按离透视图边缘的距离平滑过渡。球面纹理的经度导数在背面接缝上取最短距离。 WebGL 2 不可用时使用 Canvas 和双线性采样。

音频要点见 [声音制作](audio.md)。点击扬声器前不会创建解码器。支持 Web Audio 时，五条音轨的增益按位置过渡，声像随视线方向计算。在播放期间切到后台会自动静音。

安装 Playwright 及其 Chromium 后运行 `python atlas/test.py build/Edinburgh.html build/qa`，也可以指定 `WV_TEST_BROWSER`。测试使用隔离的离线浏览器上下文，检查投影、换站、图例、桌面与手机布局、音轨、无 WebGL 渲染及网络请求。
