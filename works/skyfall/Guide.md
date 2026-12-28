# 苍穹对决　SKYFALL

弧光数字作品展览馆　/　004　/　02′40″　/　59 个镜头

一架 F-35A 和一架 Su-57 从雨后的机库出发。穿过北境峡湾，两名飞行员重提去年的赌约。先标记对方两次的人赢，输家请早餐。

[展览页](https://micro-xbox.github.io/ai-3d-gallery/works/skyfall/)　·　[直接进入座舱](https://micro-xbox.github.io/ai-3d-gallery/works/skyfall/Skyfall.html#pit)　·　[完整交付](https://github.com/Micro-Xbox/ai-3d-gallery/releases/tag/skyfall-004-v1)

## 先试这几处

- 到影片 00:11 看光线扫过 F-35A 的仪表板。01:01 起看 Su-57 抬头、减速、回落，随后换到 F-35A 滚转。01:38 进入白雾。
- 点「座舱」，左侧机型开关可来回切换，两边分别记住操作状态。F-35A 用一体式宽屏、右手侧杆与蓝白背光。Su-57 有两台独立的主显示器、中央操纵杆、平显玻璃和三块备用表。主仪表特写暂时隐藏正中挡住画面的握把，选「下仪表」即可操作它。
- 轻触左、右显示区域分别翻页。切到左舷台，上下拖动动力杆，可在机外联动窗口看到喷口变化。右舷台可以调航向、高度和泛光。点机外小窗可放大。按下计时键，观察计时器和按键指示灯。
- 座舱里的空白处可以拖动平移，双指或滚轮缩放。零件太小或被遮挡时，点「控件」，按中文名称搜索并点击即可操作。每架机有 63 个带动作的独立控件，包含屏幕、开关、旋钮、按键、操纵杆和踏板。源码包的 edit 目录附两份控件清单。螺钉、护圈、通风口、备用表盘和座椅拉环属于结构或装饰件。
- 点「拆解」，拉动展开滑块或点「剥离蒙皮」。选中部件后可以聚焦、单独查看、取下和放回。部件目录能找回已经取下的零件。「动力」中可展开转子和喷管，Su-57 可切换左发、右发。「对比」用相同的比例展示两机。
- iPhone 与 iPad 优先用 Safari 从上面的固定链接进入。屏幕较小时建议横屏独立打开。离线 HTML 已内嵌几何、贴图、程序与 Three.js，需支持 WebGL 2 和 WebP 的现代浏览器。若设备在「文件」中只显示静态预览，请用 Safari 打开在线版。影片为标准 H.264 / AAC MP4，含中文字幕，展页可选英语字幕。

所有机舱功能、内部布置、航图、无线电、飞行动作与得分均为本作设计的虚构内容。模型以两种真实机型的外观特征为参考，适用于展示、拆解和动画创作。无真实飞行数据、任务系统或操作规程。

## 文件

| 文件 | 用途 |
| --- | --- |
| Skyfall.mp4 | 1920 × 1080、60 帧每秒、160 秒、高码率中文版 |
| Skyfall-Stream.mp4 | 展页使用的同尺寸轻量播放版，可从展页下载 |
| Skyfall.html | 单文件交互机库，点击展页的「离线交互网页」下载 |
| Skyfall.blend | Blender 4.3.2 双场景工程，贴图与立体声混音已打包 |
| F-35A.glb、Su-57.glb | 两个独立的 glTF 2.0 模型，保留父子关系、枢轴和五段动作 |
| Skyfall-4K.zip | 八张 3840 × 2160 PNG，包括两张座舱、双机、飞行员、尾喷和机动特写 |
| Skyfall-Source.zip | 完整几何生成器、电影渲染器、建站用交互页面源码、音频原料、分轨、字幕、剪辑表和构建说明 |

下载发行页中的 **Skyfall-Source.zip** 可取得制作代码与声音素材。GitHub 自动生成的 Source code 下载项是展览馆仓库快照。工作目录中路径统一用英文。

- [Skyfall-Post.zip](https://micro-xbox.github.io/ai-3d-gallery/works/skyfall/Skyfall-Post.zip) 补充最终用到的分段成片脚本。完整渲染 59 个镜头后，可按包内 FinalCut.md 的说明从已完成的分段继续导出。源码包还保留了整片一次编码的路径。

## 编辑模型

打开 Skyfall.blend 后，在顶部场景选择器切换。

**01　Flight line / Workshop** 使用 Cycles 和 4K 输出。选择前缀为 WK 或 WR 的 MASTER 空物体，在物体属性底部展开自定义属性。将 `explode` 从 0 拉到 1 看分解。用 `canopy`、`gear`、`pilot`、`throttle` 控制舱盖、机轮、人员和动力，用 `roll`、`pitch`、`yaw` 调整舵面。小按键、拨杆和旋钮可用各自的 `value` 属性摆姿。两机除根节点外分别有 131 和 163 个组件节点，约 60.2 万和 73.0 万个三角面。集合和物体按模块命名。可用 Outliner 中的 Cast 找到两名飞行员和独立头盔组件。

**02　SKYFALL / 160 s** 是 EEVEE 动画布局。第 1 到 9600 帧按每秒 60 帧排列，带镜头标记、相机、表演、机库、地形、主光和混音。按小键盘 0 看镜头，在 FK、FR 的 MASTER 上改曲线。两个场景共享网格。仅修改其中一个场景时，可先把对应网格设为单用户。Blender 适合取景、改材质和重做动画。

电影成片和 4K 图由随附的 C++ 渲染器输出。Blender 布局保留场面调度和模型，云层、地表细节、凝结雾、热浪、雨丝、计分烟迹、镜头效果、字幕和调色由专用渲染与合成管线完成。直接在 Blender 按 F12 会得到该场景的原生渲染。Blender 内的手工修改不会反向写入 Python 建模器。

GLB 中的五段动画分别为 Exploded assembly、Canopy、Nozzle、Control surfaces 和 Fan。导入建模软件后可单独播放。屏幕实时绘制、按键状态和机外小窗由 HTML 中的 JavaScript 驱动。

## 制作源码

先解压 Skyfall-Source.zip，进入 Skyfall 目录。原生轴向为 X 向机头、Y 向左翼、Z 向上，长度用米。GLB 根节点已转到 Y 向上。

| 位置 | 修改内容 |
| --- | --- |
| src/form.py、airframe.py、finish.py、mechanical.py | 网格工具、机身截面、进气道、翼面、蒙皮涂装、内部骨架与推进组件 |
| src/flightdeck.py、cabin.py、cards.py、aviators.py | 仪表台、侧壁、踏板、字图集、主屏航图、织物、头盔、面罩与飞行服 |
| src/field.py、glacier.py、sky.hpp、valley.hpp | 机库、机场、峡湾地形、云层与大气 |
| src/story.py、lens.py、motion.py | 镜头、两机轨迹、相机和声音定位数据 |
| src/cast.hpp、light.hpp、film.hpp、fx.hpp | 光线求交、材质、薄膜反射、边缘子采样、时间重投影、光学效果 |
| src/audio.py、grade.py | 无线电剪辑、动态声像、配乐包络、混音、字幕与成片导出 |
| src/blend.py、export_gltf.py、pack.py | Blender、独立模型和网页几何导出 |
| web/main.js、air.js、systems.js、symbology.js、edges.js | 取景、拆解、交互逻辑、座舱屏幕、抗锯齿 |
| edit/ | 中英 SRT 与 VTT、完整 ASS、剪辑表、镜头采样、控件清单、混音和分轨 |

### 构建

制作环境为 Linux x86-64、Python 3.12、GCC、GNU Make、Node 24、FFmpeg 7.1、Blender 4.3.2。C++ 需要 Embree **4**、GLM、zlib 和 OpenMP。FFmpeg 需含 libx264、libass、AAC 和 loudnorm。需能使用常规和粗体的 Liberation Sans、DejaVu、Noto Sans / Serif CJK SC。Debian 可安装 libembree-dev、libglm-dev、zlib1g-dev、fonts-liberation、fonts-dejavu-core、fonts-dejavu-extra 和 fonts-noto-cjk。仅重建 Blender 文件时，还需保证 Blender 自带的 Python 能导入 NumPy 和 Pillow。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make web glb
make restore-edit
make blend
```

`make web` 首次运行时会用 npm ci 安装锁定依赖。在全新目录运行 `make all` 可从建模一直生成到影片及源码包。若系统头文件与运行库不在默认路径，示例为 `make assets CPPFLAGS=-I/path/to/include LDLIBS="-l:libembree4.so.4 -lz"`。默认限制两个 OpenMP 线程，可用 `make OMP_NUM_THREADS=8 film` 调整。

- `make restore-edit` 复用交付的混音、镜头采样和字幕。在编辑过音轨的目录中会覆盖工作副本。需要重新生成声音时，另开干净目录执行 `make audio`。两次调用 audio.py 分别生成基础声轨、按最终运动信息重新混音。
- `make assets` 生成模型、地形及渲染器。先用 `make takes CUTS="4 23 24"` 输出座舱和连续机动三镜，输出到 work/takes。镜号从 0 开始，帧号在剪辑表与 Blender 中从 1 开始。只想试一帧时可在 assets 后执行下方管道。
- `make stills` 生成 4K 图集，每像素八个子样本。会复用已生成的 PNG。需要重做某图时，先将对应的 PNG 移出 out 目录。
- `make film` 完成逐帧渲染、拼接、字幕和两版 MP4。单镜完成后才更名，重复执行可跳过成品。修改模型或镜头后，用 `make takes CUTS="--replace 4"` 强制更新指定镜头，全部镜头齐备后运行 `make grade`。完整 CPU 渲染需要数小时乃至更久，速度视硬件而定。不同软件版本的编码、字体和细微采样可能有差异。
- `make source` 创建带 SHA-256 清单的源码归档。可在解压根目录运行 `sha256sum -c SHA256SUMS.txt` 核对交付文件。

```bash
python -c 'import sys;sys.path.insert(0,"src");from story import exposure;sys.stdout.buffer.write(exposure(743).pack())' \
  | work/camera 1920 1080 1 1 \
  | python src/unpack.py 1920 1080 work/frame-
```

### 声音与来源

- 画面全部由程序建模、绘制贴图和三维渲染得到。外观参考公开三视图和照片。未导入成品机模、实拍飞行视频或生成式图片。
- 高度采样取自 [AWS Terrain Tiles](https://registry.opendata.aws/terrain-tiles/)，来源说明见 [地形数据归属](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)。原始高度已随包提供，用于重塑虚构峡湾及绘制同源航图，无需在线地图服务。
- 音乐、两段喷气声源与三名虚构角色的英文合成对白由 OpenAI Sound 为本作生成。音频脚本根据镜头、速度和距离设计引擎声、环境声和混响，再与对白、配乐混合。edit/ 下的 score、radio、effects 三条 FLAC 分轨均从零秒开始，48 kHz 立体声。mix.wav 含最终限幅和淡入淡出。母带测量约 −15.28 LUFS、−1.72 dBTP。
- 网页使用 Three.js r160 和 fflate，打包使用 esbuild。许可文本在 thirdparty 内。网页运行时无需连接外部脚本或临时服务器。
