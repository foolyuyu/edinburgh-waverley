# 爱丁堡，雨后 · Edinburgh after rain

沿威弗利桥向南，穿过铁路上方的灰光，沿 Cockburn Street 爬上皇家一英里。到圣吉尔斯教堂向西，顺维多利亚街下坡到井边，再穿进商铺之间的石梯，从上一层露台走到城堡门楼。全程在同一座按米建模的 Blender 街区里。

[下载 Blender 工程与作品](https://github.com/foolyuyu/edinburgh-waverley/releases/tag/v1.0.0) · [如何重新生成与扩建](docs/production.md) · [测绘、摄影和建筑档案](docs/sources.md) · [机位和街景对照](survey/viewpoints.md) · [全景](docs/atlas.md) · [声音](docs/audio.md) · [交付检查](docs/validation.md)

![沿威弗利桥看向圣吉尔斯石冠，Cycles 渲染](docs/plates/Waverley.jpg)

## 先走一段

1. 从上面的私有下载页取 `Waverley.blend`，在 **Blender 4.5 LTS** 中打开。源代码压缩包不含成品。模型已打包贴图、环境光和字体，单独打开即可使用，无须启用脚本。
2. 打开时停在 **48201** 帧。将鼠标移到 3D 视口，按空格播放，再按一次暂停。整段为 19 分 01 秒，约 1.54 公里。初始使用实体模式，便于移动。要看湿石路、水反、玻璃和窗灯，请按 **F12**，或切换到渲染视图等待 Cycles 收敛。
3. 在底部时间轴的当前帧框直接输入帧号。试试 `1` 看桥头，`57` 穿过石拱，`20614` 看彩色拱窗，`20635` 到作家博物馆，`20684` 在城门里转身。`10` 和 `20690` 是两个空中视角。
4. 要从桥上自由行走，在初始视口按小键盘 `0` 离开相机。没有小键盘时用 **View › Cameras › Active Camera**。选择 **View › Navigation › Walk Navigation**，鼠标环顾，`WASD` 移动，`Q` 和 `E` 升降。建议先另存工作副本。视口导航不限制你穿过实体。

想按地名找路并保留自己的取景，可以使用 [Waverley 侧栏](navigation/README.md)。下载 `Navigation.zip`，将解压出的文件与模型放在一起。在 Mac 上用 `Explore-Waverley.command` 启动，或在 Blender 的文本编辑器里运行 `Waverley.py`。在三维视口按 `N` 即可找到面板。

工程内的文本编辑器有中文说明、镜头目录和资料来源。`00  Photography` 中各机位、步行相机、短片分镜、连续路线分别编组。`18  After the rain` 可切换人群。大纲里的眼睛只影响视口，渲染可见性用相机图标控制。

## 路线与岔口

[从桥上一直走到城门](docs/continuous/README.md) 收录了 J 段的 24 幅沿途画面和 3 幅离开路线后拍的街景，每幅附帧号和焦距。试试把 `66727`、`67076`、`67563` 和 `68209` 连起来看，石阶从店铺之间通到屋顶露台。

| 线路 | 画面起止帧 | 长度 | 这一段能看到什么 |
| --- | --- | ---: | --- |
| **J** | **48201–75585** | **1,538.4 m** | 连播 A、E、F、I。桥上 48201，教堂西侧 58281，老井 64785，尖塔 69969，城门里 75585 |
| A | 101–10181 | 661.0 m | Waverley Bridge、Market Street、Cockburn Street、High Street、West Parliament Square |
| B | 10201–15265 | 302.3 m | 从 Warriston’s Close 上行，穿过拱道，再从 Advocate’s Close 回到山脚 |
| C | 15401–17633 | 116.3 m | 从车站一侧进入 Fleshmarket Close，沿石阶到咖啡馆转角 |
| E | 20701–27205 | 333.4 m | 经过两座图书馆，转入 Victoria Street，沿下层街道走到 West Bow 的井边 |
| F | 27301–32485 | 266.8 m | 从街面穿进折梯，沿 Victoria Terrace 和 Upper Bow 攀上 Lawnmarket |
| G | 32601–38049 | 279.4 m | 从 Lady Stair’s Close 进入 Makars’ Court，经 Fisher’s Close 返回露台 |
| H | 38101–42421 | 224.0 m | 由作家庭院下行至 North Bank Street，绕过银行回到教堂 |
| I | 42501–48117 | 277.2 m | 从 The Hub 旁上行，经过 Camera Obscura 与 Cannonball House，横穿广场进入门楼 |

八段相机轨迹合计约 2.46 公里，含折返和共用路段。J 是独立烘焙的连续镜头，长度不重复计入。**D** 在 `18001–20580`，为内城短片的 22 段剪辑。**190** 个静态取景分布在 `1–98` 与 `20601–20692`。路线上已有 70 个章节标记。

![市场街、转角咖啡馆、拱道和圣吉尔斯](docs/plates/Cockburn.jpg)

## 同一条街可以有两层

维多利亚街上，水从铁栏杆下的檐口流过下层铺面。向下能看见石路尽头的井，往上则是与橱窗错开的门、平台和踏步。在第 `20618` 帧看折梯，`20621` 帧站到栏杆后，`20626` 帧回到街面。三处都可以离开相机继续走。

![下层商铺、井、折梯与上层露台](docs/plates/Bow.jpg)

## 从作家庭院到城门

在 `20635` 抬头看作家博物馆的角楼。沿 G 段走出院子，回到 Lawnmarket 后，从 `69969` 接上连续路线。经过 The Hub 的尖塔和 Boswell’s Court 的石拱，穿过广场，进门后在 `20684` 回头。远处的尖塔可以用来辨认刚才走过的路。

![作家博物馆、石拱的灯、广场与门洞内的反向视角](docs/plates/Castlehill.jpg)

## 其他观看方式

| 作品 | 观看方法 |
| --- | --- |
| `Edinburgh.html` | 保存到电脑后用浏览器打开。47 处可旋转的固定全景，三幅分区图。拖动环顾，滚轮变焦，点路上箭头转场，`M` 看地图，`H` 隐藏控件，`Home` 回正。声音默认关闭，单击扬声器开启五层环境声。全部内容随文件离线保存。 |
| `Edinburgh.kmz` | 在 Google Earth 中打开八条线路和 47 个站位。选择号码查看取景、方向和工程帧。也可直接在 [机位表](survey/viewpoints.md) 查看附近街景。桥面和露台在地图上为平面投影。 |
| `After-Rain.mp4` | 107.5 秒、24 fps、1600 × 960。由 2,580 帧 Cycles 画面组成，附 22 章、双语可选字幕和 48 kHz 立体声。短片走到内城，完整西段见工程和导览。 |
| `Field-Guide.pdf` | 20 页横向图册，含街区总图、路线高程、八组街景、三张站点分区图和所有静态镜头焦距。点街景可以跳到目录。 |
| `Plates` | 48 张 3600 × 2194 的 16 位 RGB PNG，按东西段分包下载。文件名开头是工程帧号。部分图单独调整了曝光与焦点。 |

## 砂岩与雨水

![桥面、石块路、店铺灯光和巷道](docs/plates/Rain.jpg)

路缘的水膜和轮迹区分石板、石块与修补过的沥青。603 段外墙用第二套 UV 把煤烟、石块修补和锈水痕迹放到相应的窗台、檐口、管道与灰缝处。玻璃与湿路反射阴天的天空，山谷和屋顶的远近层次由相机深度控制。

地块定位使用 OpenStreetMap 轮廓。地形、屋顶与远景参考苏格兰政府第五期激光雷达测绘的四幅点云。桥、铁路和商铺屋顶的上层步道分别建模。以 Market Street 环岛为原点，英国国家格网 E 325702、N 673738，基准高程 60 米。局部 X 轴从格网东向北转 14°，Y 轴沿桥向北，Z 向上。

## 作品范围

这是当代历史街区的外景研究。起点根据公开的雨中桥景和向南的实景照片选定。街道与楼群参考多时点资料，立面、店内陈设、天气、人物和交通包含创作性判断。人物与车辆停在一个瞬间。精度集中在标出的街道，拱道和部分店内可见空间做了纵深。背街、远景和城堡深处以轮廓或简化构件为主，步行线在门洞内结束。全景只在站点之间切换，任意平移和取景请用 Blender。

短片、前 23 处全景与东段 22 幅成片拍摄于西延之前。相同帧在最终工程中重拍，远景、人物与材质可能有差异。路线长度和高程供观察与取景，不能用作现场测量或安全指引。

## In English

Download `Waverley.blend` from the private release. Open it in Blender 4.5 LTS and press **Space** in the 3D viewport at frame **48201**. The continuous walking shot reaches the church at **58281**, the well at **64785**, the Hub at **69969** and the castle gateway at **75585**. Press **F12** for a Cycles photograph. For a free walk from the bridge, leave camera view with **Numpad 0**, then select **View › Navigation › Walk Navigation**. No add-on or connection is required. Still cameras occupy frames **1–98** and **20601–20692**.

Use the [georeferenced camera index](survey/viewpoints.md) to compare the 47 view centres with nearby street imagery. `Edinburgh.kmz` includes the eight plan traces and a rendered thumbnail for each station.

This is an interpretation of contemporary Edinburgh drawn from several survey and photographic dates. The interior of the castle, most building interiors and some distant roofs are simplified. Pedestrians and traffic are still. The film, first 23 panorama stations and 22 eastern plates predate the western extension. See [survey and sources](docs/sources.md) for individual references.

## Credits

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0. Scottish Government LiDAR Phase 5. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Contains OS data © Crown copyright and database right 2016. [Poly Haven](https://polyhaven.com/license) materials and skies, [MakeHuman](assets/people/README.md) head and hand geometry, and [audio sources](docs/audio.md) under CC0. EB Garamond, Inter, Oswald, Noto Sans SC and Noto Serif SC under SIL OFL 1.1. License texts accompany the [scene faces](assets/fonts/) and [publication subsets](book/). Reference photographs and Google imagery are not distributed with this project.
