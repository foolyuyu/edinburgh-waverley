# 雨停后的城市

片中的空间由四个听觉线索串起来。桥上能听到电车铃与远处的车轮，越过环岛后石块路上的鞋底渐响。拱道挡住交通声，近旁的落水管和混响浮了上来。爬到高街，声场又重新打开。最后一声钟和第一幅画面里的石冠相呼应。

电车、鸟鸣和从城堡听到的环境声录自爱丁堡。列车使用英国户外录音，其他环境声与脚步来自不同地点。钟声以多组不同衰减速率和频率比的正弦波合成。桥下与巷内的反射是人工设计的。这是一套配音，无意还原某日的同步现场或某一口钟的音高。

## 原始录音

通过 [Openverse](https://openverse.org/) 查找的 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) 素材。源文件为 Freesound 提供的高质量 MP3 预览，保留在 `assets/audio`。清单包含原始落地页、下载地址、许可、作者、文件长度和 SHA-256。未经处理的参考录音与最终混音分开保存。

| 音轨 | 作者 | Freesound 录音 |
| --- | --- | --- |
| city | DJWiggles | [Sounds From Edinburgh Castle](https://freesound.org/people/DJWiggles/sounds/712566) |
| tram | AmazingRolo | [tram bell.wav](https://freesound.org/people/AmazingRolo/sounds/448366) |
| birds | Bpianoholic | [Birds Edinburgh](https://freesound.org/people/Bpianoholic/sounds/494753) |
| crowd | gecop | [geroezemoes.wav](https://freesound.org/people/gecop/sounds/640254) |
| rain | kyles | [rain medium on street pavement.flac](https://freesound.org/people/kyles/sounds/454143) |
| eaves | Motmant | [Exterior After Rain Ambience](https://freesound.org/people/Motmant/sounds/334477) |
| pipe | jc144940 | [water dripping from gutter to ground.aiff](https://freesound.org/people/jc144940/sounds/180948) |
| tyres | jc144940 | [cars passing on wet road.aiff](https://freesound.org/people/jc144940/sounds/180933) |
| train | jackmichaelking | [Passing Train in Woods UK.WAV](https://freesound.org/people/jackmichaelking/sounds/527837) |
| stone | TRP | [120807 Footsteps up stone stairs, slow, boots, echo, Aarhus.wav](https://freesound.org/people/TRP/sounds/616615) |
| sneakers | xkeril | [Footsteps stone + sneaker](https://freesound.org/people/xkeril/sounds/677069) |
| boots | SoftDistortionFX | [Concrete Footsteps](https://freesound.org/people/SoftDistortionFX/sounds/465299) |
| splash | cybergrrl | [boots on wet path.wav](https://freesound.org/people/cybergrrl/sounds/334519) |

## 重建声音

安装 `requirements-media.txt` 中的依赖，完成场景生成之后，在项目根目录运行 `python tools/soundscape.py`。脚本会先校验源文件，再读取 `build/edit.json` 的镜头时长。输出在 `build/sound`。

- `After-Rain.wav` 为 48 kHz、24 bit、双声道的电影混音。它与画面等长，共 107.5 秒。按 ITU-R BS.1770 测得综合响度约 −20.5 LUFS，真峰值约 −2.0 dBTP。
- 五个 MP3 分别对应天空、铁路、廊道、街市、钟楼。周期各不相同。导览通过 Web Audio 淡入淡出、调节低通滤波并根据视线方位在声道间分配能量，关闭页面或切换到后台时停止。初始为静音。无 Web Audio 时只播放天空底声。
- 只需生成其中一项时可用 `--only film`、`--only atlas`，校验录音用 `--only verify`。声音以独立媒体交付，Blender 里没有自动执行的混音脚本。
