# 弧光 · ARC GALLERY

[展厅](https://micro-xbox.github.io/ai-3d-gallery/) · [九十秒以内](https://micro-xbox.github.io/ai-3d-gallery/works/sub-90/) · [潮騒](https://micro-xbox.github.io/ai-3d-gallery/works/shiosai/) · [光子环](https://micro-xbox.github.io/ai-3d-gallery/works/photon-orbit/)

站点仅依赖 GitHub Pages 托管的静态文件。Python 3.10+ 标准库生成页面。GitHub Actions 在每次推送至 main 时构建并发布。拉取请求只做构建检查。

## 新增作品

1. 在 works 下新建独立目录，例如 works/sea-light/。目录名用小写英文、数字和连字符，它将成为永久网址的一部分。
2. 把公开展示的视频、封面、工程压缩包和可选交互网页放在新目录中。复制 works/photon-orbit/work.json 到新目录，改成全新的正整数 number，修改标题、介绍和文件名。文件路径相对作品目录，文件名用英文、数字、点、连字符或下划线。不要放入凭据和私密文件。
3. images 数组至少有一张横幅，首图兼作海报。video 是网页播放版，original 是原版下载，可用相同文件。interactive 可省略，建议提供能离线打开的单文件 HTML。project 是工程下载。交互页请使用相对路径和本地资源。index.html 由脚本生成。
4. 提交并推送至 main。所有作品自动加入首屏直达栏，按编号从新到旧排列。左右箭头和滑动可切换主画面，旧作品保留在索引与原网址。无需手改首页。GitHub Actions 上的绿色部署状态表示发布成功。

## 本地检查

```sh
python3 build.py
python3 -m http.server 8080 --directory _site
```

构建结果在 _site 中，可从子目录提供服务。发布前检查手机和桌面布局、视频播放、下载与交互。

## 归档约定

每件作品使用独立目录并一次提交完整文件。发布检查通过 Git 历史核对旧文件，修改或删除会中止部署并保留最后一次正常发布。可将报错文件从提示的提交恢复并提交修复。新版作品请使用新目录和新编号。修改公共外观请编辑 assets 或 build.py。

避免单文件接近 GitHub 的 100 MiB Git 限制，留意 Pages 站点 1 GB 的发布容量。光子环的原始 1080p 视频原样归档，页面默认播放较轻的 720p 版本。源码 ZIP 内含 Three.js 许可证和构建说明。没有使用需要后台程序的预览服务。

可选 downloads 列表支持补充工程说明、分层文件等下载项。每项包含 file 和 label，可参考 works/shiosai/work.json。

《九十秒以内》的完整下载版超过 Git 单文件限制，存放于 works/sub-90/_parts。work.json 的 segmented 字段以成片文件名为键、原始 MP4 的 SHA-256 为值。构建时按从 000.part 开始的顺序合并，并校验完整文件。GitHub Pages 实际提供可拖动、可直接下载的单个 MP4。网页播放版使用相同帧率、画幅与片长，降低网络流量。
