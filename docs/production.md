# 重建与扩建手册

[`Waverley.blend`](https://github.com/foolyuyu/edinburgh-waverley/releases/tag/v1.0.0) 可以独立打开。以下流程用于改建、换机位、重新渲染及打包。所有命令从仓库根目录运行。`build/` 是本地产物目录，重新构建会覆盖中间数据和指定的工程，手动编辑过的工程请另存。

## 从已登记的测绘数据开始

几何阶段使用 CPython 3.12。导入、打包和渲染使用 Blender 4.5 LTS 的内置解释器，制作时使用 4.5.17。把 `BLENDER` 指向本机可执行文件。`requirements.txt` 足以生成核心场景。出版、声音和测试使用 `requirements-studio.txt`，它包含前者。固定版本记录本次使用的环境。

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-studio.txt
export BLENDER="/Applications/Blender.app/Contents/MacOS/Blender"
python tools/credits.py
python tools/soundscape.py --only verify
python model/district.py
WV_FILE="$PWD/build/Waverley.blend" WV_PACK=1 \
  "$BLENDER" -b --factory-startup -t 7 --python-exit-code 1 -P model/blend.py
```

`survey/` 存放配准后的轮廓、高程和建筑采样。`assets/` 有用到的扫描贴图、HDRI、字库、人物局部网格及声音素材。正常建模无须重新下载激光点云或查询地图。如果要刷新范围，先读 [资料来源与原始文件名](sources.md)。对照用的街景和摄影从未作为贴图放进工程。

1. `model/district.py` 整合各区，输出 `build/city.wv`、`cast.json`、`walks.json` 和 `runoff.png`。`city.wv` 是 ZIP 容器，`index.json` 给出分组名、灯、实例、文字、相机与测绘统计。其余条目是顶点、面、材质槽与 UV 数据。
2. `model/blend.py` 重建 Blender 集合和材质节点树，生成可编辑的相机曲线、时间标记、合成器、工程内说明和 `build/edit.json`。`WV_PACK=1` 会把图片与字体打入工程并使用相对路径。`WV_FILE` 决定保存位置。仅设 `WV_FILE` 可保留外部资源链接，便于材质迭代。
3. `model/follow.py` 先生成八条分段曲线，再逐帧采样 A、E、F、I，拼接成独立的 J。接缝共用一个位置，在水平角上消除整圈跳变。直接在 Blender 修改分段不会改变 J，若要同步需更新路线源文件并重新执行构建。

## 哪里适合继续扩建

本地坐标单位为米。格网坐标用 OSTN15 从经纬度转换到 OSGB。若格网位置为 E、N，高程为 h，令 `e = E - 325702`、`n = N - 673738`，则 `x = e cos 14° + n sin 14°`，`y = -e sin 14° + n cos 14°`，`z = h - 60`。楼层和室内标高使用全局 Z。局部立面框架 `Frame(A, B)` 的外法线位于有向边 A 到 B 的右侧。

| 工作对象 | 先看这些文件 | 注意点 |
| --- | --- | --- |
| 街区基准 | `siteplan.py`、`bowplan.py`、`hillplan.py` | 路面、铁路、桥梁和露台有各自的纵坡。同一组 XY 可能存在多层可行走表面。 |
| 桥头与车站 | `bridge.py`、`railway.py`、`promenade.py`、`market.py` | 从桥面与轨道高度分别检查栏杆、挡墙和玻璃顶。 |
| 弯道与窄巷 | `gateway.py`、`rows.py`、`wynds.py`、`exchange.py` | 沿途回望检查背立面、拱道净高、窗台进深和室内遮挡。 |
| 深色石材 | `stonework.py`、`palette.py`、`accretion.py`、`shaders.py` | 保留主 UV 的米制密度。`Patina` 单独对应 6144² 雨痕图，R 为烟渍和冲刷，G 为修补，B 为锈迹。 |
| 双层街道 | `bowground.py`、`bowshops.py`、`terrace.py`、`westbow.py` | 从街心、井边、折梯、栏杆上方四个角度检查衔接。 |
| 高街与山脊 | `kirk.py`、`crown.py`、`makars.py`、`highkirk.py`、`castlefront.py`、`castle.py` | 从谷底和城门反看屋顶。次要建筑与远景体块的分工见 `town.py`、`gate.py`、`horizon.py`。 |
| 路人和交通 | `travellers.py`、`westlife.py`、`vehicles.py` | 人物与车辆为静态。实例源在 Library 里，没有全部展开成独立网格。 |
| 摄影 | `district.py`、`westviews.py`、`walk.py`、`westwalk.py`、`edit.py`、`follow.py` | 静帧镜头按帧号索引。新增镜头时注意保留已发布帧号，避免覆盖分段范围。 |

这些路径均相对于 `model/`。增加一座近景建筑时，先找到对应的地块标识，检查它是否已经被远景生成器占用。把旧的简化体量从该批次排除，在 `district.main()` 中按街区调度新几何，放在 `accretion.bake()` 前。`mesh.group()` 建立分组并写出上一个分组，`stonework.pierce()` 和 `pipework()` 将真实窗洞及落水管传给风化贴图。阴天、低云、湿路反射和远景雾气的入口是 `render_setup.py` 与 `shaders.py`。

现有成品的验收脚本锁定了本版范围。新增街区后按实际变化更新视角数量、分段和图册分页的断言，保留原线路的检查。

## 画面与通行检查

```sh
WV_AUDIT="$PWD/build/archive.json" \
  "$BLENDER" -b build/Waverley.blend -t 7 --python-exit-code 1 \
  -P tools/through.py -P tools/archive.py -P tools/vantages.py \
  -P tools/crowd.py -P tools/clearance.py
```

- `through.py` 需要工程停在初始帧，所以第一个执行。它逐帧比对 J 的位置、朝向、焦距和移轴，处理三个共同端点。
- `archive.py` 检查贴图和字体打包、资源路径、电影剪辑连续性、首尾和中点近遮挡。`vantages.py` 检查 190 个静态机位的中心及边缘近遮挡。高处仰视的中心光线允许落在天空。
- `crowd.py` 检查 429 个站位。`clearance.py` 采样八条路线的全部 44,456 帧，对脚下表面、高差、行进速度、眼前和侧面空间做射线检测。快速迭代可以用 `WV_TEST=EF WV_STRIDE=6` 只查部分样本。射线仅覆盖检查方向和轨迹，无法保证任意游走时都没有碰撞。

用 `WV_SHOT` 快速试拍多个帧号，输出名里的 `%` 会由脚本替换。正式图集、全景和短片的渲染脚本支持从中断处继续。硬件自动选用可用的 Cycles 设备，无可用 GPU 时回退 CPU。内存有限时，分批运行各个进程。

```sh
WV_IMAGE="$PWD/build/view-%.png" WV_WIDTH=1200 WV_HEIGHT=732 WV_SPP=12 WV_SHOT=1,57,20614,20684 \
  "$BLENDER" -b build/Waverley.blend --python-exit-code 1 -P model/shot.py
export WV_PLATES="$PWD/build/plates"
"$BLENDER" -b build/Waverley.blend --python-exit-code 1 -P tools/plates.py
python tools/package.py build/plates build/release Both
python tools/showcase.py build/plates build/preview
```

`tools/plates.py` 的 `VIEWS` 记录帧号、曝光补偿、焦点和光圈。每张为 3600 × 2194 的 16 位 PNG，Cycles 自适应采样上限为 96。`WV_SELECT=1,73,20684` 可以选拍，`WV_FORCE=1` 会覆盖选中成片。`package.py` 回读 PNG 签名、尺寸、位深和压缩包内的 SHA-256。`showcase.py` 只派生预览，不改原始像素文件。

## 全景、短片和图册

```sh
export WV_PANO="$PWD/build/panorama"
"$BLENDER" -b build/Waverley.blend --python-exit-code 1 -P tools/panorama.py
"$BLENDER" -b build/Waverley.blend --python-exit-code 1 -P tools/detail.py
python tools/soundscape.py
python atlas/build.py build/panorama build/plates build/Edinburgh.html --sound build/sound
python -m playwright install chromium
python atlas/test.py build/Edinburgh.html build/atlas-audit
python book/guide.py build/plates build/Field-Guide.pdf --poses build/panorama/survey.json
python book/check.py build/Field-Guide.pdf
export WV_FRAMES="$PWD/build/film"
"$BLENDER" -b build/Waverley.blend --python-exit-code 1 -P tools/film.py
python tools/picture.py build/film build/sound/After-Rain.wav build/After-Rain.mp4
```

全景 `WV_SELECT` 取值为站号 1–47。全景与中心透视镜头共享光心。导览的地图由 `atlas/survey.py` 从生成模型的坐标、路线和地形构图。浏览器端使用 WebGL 2，支持 Canvas 回退。验证时在断网上下文中执行，设置 `WV_TEST_BROWSER` 可指定本地 Chromium 可执行文件。详见 [导览设计](atlas.md) 和 [声音制作](audio.md)。

`book/guide.py` 使用已收录的中文子集。修改中文内容后若需补字，将 Google Fonts 的 [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc) 和 [Noto Serif SC](https://github.com/google/fonts/tree/main/ofl/notoserifsc) 可变字体及各自的 OFL 文件放入同一目录，分别命名为 `Sans.ttf`、`Serif.ttf`、`Sans.txt`、`Serif.txt`。`python book/typefaces.py 字体目录` 会验证原字体 SHA-256，取固定字重后重新生成子集和许可。图册交付时不用 `--proof`。

短片按 `model/edit.py` 的剪辑表拍摄。`WV_BEGIN` 与 `WV_END` 选择起止帧。`picture.py` 合成立体声、两轨可选字幕及章节，再完整解码验帧。首批 23 站、东段成片和短片来自扩建前的场景。重新拍摄时使用的是当前模型和当前渲染器，画面可能不同。

## 地图配准

`tools/fieldmap.py` 从 `survey.json` 中读出各个相机的光心、局部朝向和俯仰角，从 `walks.json` 读取八条分段轨迹。用真实格网变换把光心与前方 20 米处各自投回地球坐标，计算真北方位。这里只处理水平坐标，高程字段保留工程内基准。平面折线允许 6 厘米的简化距离。反算误差仅衡量坐标运算的可逆性。

先将 [OSTN15](https://cdn.proj.org/uk_os_OSTN15_NTv2_OSGBtoETRS.tif) 放入 `raw/`。在完成全景和中心透视渲染后运行下列命令。它会重写 [机位表](../survey/viewpoints.md) 与 [GeoJSON](../survey/walks.geojson)，也可以用 `--survey build/check` 指定单独的输出目录。生成表格和线路时省略 `--archive` 即可跳过 KMZ 与图片。

```sh
python tools/fieldmap.py build/panorama raw --archive build/Edinburgh.kmz
```

`doc.kml` 包含编号、工程帧、拍摄方向、局部坐标和模型高程。47 张图取自 `centre-*.jpg`，按站点视角裁到同一水平视场。点击描述中的地图、街景链接才会发起对应的外部请求。另见 [Google Maps 网址参数](https://developers.google.com/maps/documentation/urls/get-started)、[KML 元素](https://developers.google.com/kml/documentation/kmlreference) 和 [KMZ 相对路径](https://developers.google.com/kml/documentation/kmzarchives)。

## 测试取景面板

`navigation/Waverley.py` 可单独分发，不依赖构建脚本。先在空白 Blender 进程中按本版相机曲线重建测试环境，以一个侧移后才可见的红色标靶检查取景、渲染、回到原帧及保存后重开。再用单独进程在打包工程上验证全部入口、视线与新增的时间标记。第二条只操作内存中的副本。若 `WV_PANO` 下有 `survey.json`，还会对照环景的光心与朝向。

```sh
"$BLENDER" -b --factory-startup --disable-autoexec -t 1 --python-exit-code 1 \
  -P navigation/test_operators.py
WV_PANO="$PWD/build/panorama" \
  "$BLENDER" -b build/Waverley.blend --python-exit-code 1 -P navigation/check.py
```

要同时生成与模型并排存放的四个文件以及独立的导航下载包，运行下列命令。脚本将文件回读并检查内容与 Mac 启动器的执行权限。

```sh
python navigation/package.py build build/release
```

## 复查连续路线和离线取景

[沿途的 24 幅画面](continuous/README.md) 使用交付版的连续摄影机，直接在每段的起点和选定章节取样。保留原镜头的焦距、垂直移轴和场景曝光。输出为 PNG，文档中另存为相同尺寸的 JPEG。

```sh
mkdir -p build/through
export WV_SHOT=48201,49899,51237,52718,53657,55963,58281,60170,60810,62596,64785,65803,66727,67076,67563,68209,69192,69969,70961,72226,72745,73965,75063,75585
WV_IMAGE="$PWD/build/through/%.png" WV_WIDTH=1500 WV_HEIGHT=914 WV_SPP=48 WV_BITS=8 \
  "$BLENDER" -b --factory-startup --disable-autoexec build/Waverley.blend --python-exit-code 1 -P model/shot.py
unset WV_SHOT
```

最后三张在完整工程的一份临时副本中拍摄。使用未改动的工程和新的输出目录。程序调用面板的定位、脱离和新建相机操作，将视口移开并转向。在退出面板并重新打开副本后，检查眼位、方向、焦距、地面和视线，再渲染三张图。临时副本在结束时移除。

```sh
WV_PHOTOS="$PWD/build/sidewalk" \
  "$BLENDER" -b --factory-startup --disable-autoexec build/Waverley.blend --python-exit-code 1 -P navigation/field_test.py
```
