# 在街区里自由取景  ·  Waverley

`Waverley.blend` 可以单独使用。这个可选面板负责找路、从镜头切到自由视角，以及记录自己找到的机位。它只在当前 Blender 进程中注册，不联网，不安装插件，不修改用户偏好。

## 打开

1. 从私有发布页分别取 `Waverley.blend` 和 `Navigation.zip`。解压后把 `Waverley.py` 和两个 `.command` 文件放在模型旁边。建议先另存工程副本，以免覆盖原版。
2. 在 Mac 上双击 `Explore-Waverley.command` 启动新的 Blender 实例。`Open-Waverley.command` 只是普通打开模型。若系统阻止启动脚本，可直接用 Blender 4.5 LTS 打开模型，在 **Text Editor** 中选择 **Text › Open** 载入 `Waverley.py`，检查后按 **Run Script**。Windows 和 Linux 也可采用文本编辑器的方法。无需为工程开启自动执行。
3. 回到 **3D Viewport**，将鼠标移到画面内按 `N`，在右边选择 **Waverley** 标签。如果偏好使用命令行，确保下方的 `blender` 指向 4.5 LTS，终端工作目录为模型所在的文件夹。

```sh
blender --factory-startup --disable-autoexec Waverley.blend --python Waverley.py
```

## 走一段，留一张照片

- **定位**　点“寻找街道、站号或相机”，可搜 `Cockburn`、`老井`、`站 30` 或 `20684`。另外有桥上、教堂、老井、尖塔、城门五个连续路线入口。任一入口按空格即可从那里向前播放。再次按空格暂停。
- **离开镜头**　点“从当前镜头出发”。面板保留摄影机眼位和画面中心的视线，包含建筑镜头的垂直移轴。自由视口和最终照片的长宽比及视野可能不同。
- **前行**　点“自由步行”，鼠标环顾，`W A S D` 移动，`Q E` 升降。左键确认终点，`Esc` 撤销这次步行。也可用 **View › Navigation › Walk Navigation**。这是 Blender 原生视口移动，可能穿过墙面、路人和台阶。
- **拍照**　在自由透视视口设焦距，点“新建自选相机”，确认取景后按 `F12`。在结果窗口选择 **Image › Save As** 保存图像。工程的 `My photographs` 集合中会多一台独立相机，时间线原播放区间之后增加一个绑定标记。首张从 `76001` 开始，保持原播放终点 `75585`。新标记让渲染和重开工程都能找到这台相机。再取景时可搜 `P001` 或其帧号。
- **回程**　点“回到时间轴相机”返回离开时的路线帧。即使从一台自选相机再新建一台，回程仍指向最初的路线。另存 `.blend` 可保留这些机位，下次直接输入帧号就能拍摄。若移除照片，也请移除它在时间线末尾对应的标记。

## In English

Open the model in Blender 4.5 LTS. Run `Waverley.py` once in the Text Editor, or use the command above. The two macOS launchers are optional. Press **N** in a 3D Viewport and select **Waverley**. Search using an English street name, frame number or station number. Press **Space** to play or pause. Leave the camera with **从当前镜头出发** or start **自由步行** directly. Use the mouse and WASD, with Q/E for height. Confirm with the left mouse button or cancel with Esc. The viewport has no collision guarantee.

In perspective view, choose a focal length and click **新建自选相机**. Render with **F12** and use **Image › Save As** for the picture. **回到时间轴相机** returns to the original shot. Save a copy of the blend to retain the new camera and its dedicated marker after the playback range. These shots start at frame 76001 and will work without the companion script when reopened. Your other scene edits will also be part of the saved copy.
