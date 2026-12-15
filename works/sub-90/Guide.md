# 九十秒以内 · SUB 90

新加坡滨海湾的灯下，16 号只有一圈机会。目标是 1 分 30 秒。第一个计时点落后 117 毫秒，过桥时差距扩大到 314 毫秒。十三号弯的最低速点，车内只剩下被头盔压低的引擎声和心跳。最后一段直道，差距只剩 80 毫秒。

这是以 2024 年 Ferrari SF-24 及滨海湾街道赛道为原型的独立三维短片。单圈时间、分段、无线电及情节均为创作设定。画面由几何体、材质和程序化光照生成，没有使用真实比赛视频或 AI 生成图像。镜头跟随 16 号赛车，头盔内没有真人面部模型。

## 观看和编辑

- 展厅提供 112 秒的 1080p60 H.264 影片。内嵌版为 Sub90-Stream.mp4。下载版 Sub90.mp4 保留较高码率。两版均为 BT.709、4:2:0、AAC 48 kHz 立体声，索引置于文件开头。
- SF24.html 为独立的触控三维展台。拖动旋转，双指缩放或平移，底部可切换整车、前翼、座舱和车尾。用浏览器打开。本地文件预览器可能禁用脚本。
- Sub90.blend 包含两个场景。01 为整车编辑空间，02 为滨海湾全程动画。车身网格在两个场景中共享，编辑其中一个场景的网格会影响另一个。以 Blender 4.3.2 保存，纹理已打包。需要单独修改某个重复部件时，可先把其网格设为单用户。
- Sub90-4K.zip 收录四张原生 3840 × 2160 PNG，分别为 Titanium、Apex、Slipstream 和 Line，使用与影片相同的渲染器和独立静帧机位。
- Sub90-Source.zip 收录完整建模、渲染、声音、剪辑和交互页源码，附锁定的运镜、运动数据、声音分轨及母带。Review.zip 保存制作期四轮盲评的原文、对应关系、渲染样本和出处。

## 场景坐标及时间

采用米制。车头沿局部 +X，赛车左侧为 +Y，向上为 +Z。整车由 5,060 个程序化建模部件组成，共 603,015 顶点、997,104 三角面和 12 个运动组。相同名称和运动组的零部件在 Blender 内合并为 1,132 个可编辑组件。车轮、立柱、方向盘、DRS、头盔和车体的控制原点彼此独立。街道、建筑、桥梁、灯具、观众和植物使用 1,442,050 个基础三角面，另有 15,755 个实例，共用 70 种原型。轻量网页重新离散同一套曲面，使用 222,112 个三角面。

影片从 0 开始编号，Blender 从 1 开始。共 6,720 帧，62 个镜头。第 841 帧第一次越过计时线。虚构单圈为 89.984 秒，终点发生在成片第 103.984 秒。计时结果精度高于 60 Hz 的逐帧显示精度。运动由三维样条、速度曲线、横纵向加速度及转向等控制量构成。模拟路线依据公开平面图调整，没有逐米测绘。城市与赛车结构依据公开资料进行视觉重建，未使用车厂 CAD 或车队遥测。

## 渲染与声音

成片由项目内的 C++ 渲染器通过 Embree 4 计算可见性、反射、阴影与车辆接触。车身使用多页涂装，赛道和墙体使用扫描材质。运动模糊读取相邻时间样本及车辆局部变换。镜头另有成像、空气、热扰动和钛屑效果。Blender 版本提供相同网格、涂装、摄影机与运动曲线，使用原生节点及代理灯光。其光照、屏幕、轮胎压缩、火花和后期不会与成片逐像素一致。要重现成片可在源码包内运行下方制作流程。

配乐《一帧之间》以每分钟 120 拍、4/4 拍写作，共 56 小节。弦乐、圆号、长号、鼓、金属敲击和合成低音独立编排。V6 点火阶次、涡轮、传动啸叫、切扭、降挡补油、胎噪和赛道回声由运动数据驱动。工程师声线来自通用英语语音合成。台词由本片创作。没有使用真实车队无线电、真实车手语音或现成配乐。

## 源码复现

以 Linux x86-64、Python 3.12、GCC、Embree 4.3.3、GLM、FFmpeg 和 Blender 4.3.2 为参考环境。建议在有足够磁盘空间的工作站执行。Debian 13 可安装 build-essential、libembree-dev、libglm-dev、zlib1g-dev、libcairo2、libsndfile1、fonts-liberation、fonts-noto-cjk、fonts-urw-base35、ffmpeg、python3-venv、nodejs 和 npm。依赖包需提供 embree4/rtcore.h 与 libembree4.so.4。若开发包另外解压，Makefile 也会读取 deps/usr/include。

在解压后的源码根目录运行以下命令。

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
export OMP_NUM_THREADS=2
bash build.sh scene
bash build.sh film
bash build.sh finish
```

影片按镜头独立保存至 work/cuts。重新运行 film 会跳过已完成的素材。改动镜头后，可按起始帧和不含尾帧的范围指定重绘。例如重做首个镜头可使用 `bash build.sh film --from-frame 0 --to-frame 213 --force`。改动时间表后先运行 `python3 src/sequence.py`。若整套模型发生变动，应使用新的工作目录或为旧镜头另存备份，然后重建受影响镜头。CPU 性能、编译器、字体版本和随机样本的实现会影响速度及像素结果。

以下命令对应可单独重建的交付物。静帧、Blender 和网页导出均使用上面 scene 阶段构建的资产。

```sh
bash build.sh prints
BLENDER=/path/to/blender bash build.sh blender
npm install
bash build.sh web
```

源码包保留 work/mix 下的 48 kHz 分轨与母带，直接剪辑无需重新合成。若修改赛道或速度曲线，先运行 `bash build.sh motion`，然后重建 scene、audio、film 与 finish。若仅修改配乐，可依次运行 `python3 src/score.py`、`python3 src/mix.py` 与 `bash build.sh finish`。七句无线电干声在 src/data/speech，默认制作无需下载语音模型。所有交付文件输出至 out。

## 主要入口

| 文件 | 用途 |
| --- | --- |
| src/car.py、geometry.py、stock.py | 组装车身、悬架、轮组与材料 |
| src/paint.py、wear.py、scans.py | 涂装、磨损与路面 |
| src/singapore.py、venue.py、waterfront.py | 街道、场馆、夜景和实例布置 |
| src/lap.py、drive.h、sequence.py | 行驶线、状态、运动组和 62 个镜头 |
| src/motion.cpp、night.h、optics.h、stock.h | 光线追踪、夜间照明、成像与冲印 |
| src/powerunit.py、score.py、radio.py、mix.py | 动力单元、配乐、无线电及混音 |
| src/reels.py、cut.py | 镜头输出、字幕、计时图形与编码 |
| src/blender.py、asset_io.py | Blender 导出与几何读取 |
| src/handheld.py、web/ | 浏览器交互模型与打包 |
| SOURCES.md | 参考资料、第三方素材及许可 |

项目的后续修改可从 src/sequence.py 调整分镜，或从 src/lap.py 的速度节点和换挡表重写单圈。若只需静态造型，可直接使用 Blender 的 01 场景。
