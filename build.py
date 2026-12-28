"""Build static HTML and portable work pages with the Python standard library."""
from html import escape
from pathlib import Path
import hashlib, json, re, shutil, sys

root = Path(__file__).resolve().parent
dest = root / '_site'
def unpack_media(folder, output, manifest):
    """Publish an ordinary, seekable media file from Git-sized chunks."""
    for name, digest in manifest.items():
        if not re.fullmatch(r'[a-zA-Z0-9_-][a-zA-Z0-9._-]*\.mp4', name):
            sys.exit(f'Invalid media name {name}')
        pieces = sorted((folder/'_parts'/name).glob('*.part'))
        if not pieces or (output/name).exists():
            sys.exit(f'Missing or duplicate media: {name}')
        check = hashlib.sha256()
        with (output/name).open('xb') as dst:
            for i, part in enumerate(pieces):
                if part.name != f'{i:03d}.part':
                    sys.exit(f'Incomplete sequence for {name}')
                with part.open('rb') as source:
                    while data := source.read(1024*1024):
                        dst.write(data)
                        check.update(data)
        if check.hexdigest() != digest:
            sys.exit(f'Media checksum mismatch: {name}')

def release_assets(work, folder):
    """Optional off-site downloads must belong to this repository's releases."""
    if 'release' not in work:
        return {}
    info = work['release']
    if not isinstance(info,dict) or not re.fullmatch(r'[a-zA-Z0-9_-][a-zA-Z0-9._-]{0,95}',info.get('tag','')):
        sys.exit(f'Invalid release tag for {folder.name}')
    files = info.get('files')
    if not isinstance(files,dict) or not files:
        sys.exit(f'Empty release manifest for {folder.name}')
    eligible = {work['project'], work['original'], *(d['file'] for d in work.get('downloads',[]))}
    onsite = {work['video'], work.get('interactive'), work.get('captions'), *work['images'], *work.get('segmented',{})}
    for name,size in files.items():
        if (name not in eligible or name in onsite or (folder/name).exists()
            or not re.fullmatch(r'[a-zA-Z0-9_-][a-zA-Z0-9._-]*',name)
            or type(size) is not int or not 0 < size < 2**31):
            sys.exit(f'Invalid release asset for {folder.name}: {name}')
    return files

works = []
for folder in sorted((root/'works').iterdir()):
    if folder.name.startswith('.'): continue
    if not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', folder.name):
        sys.exit('Invalid exhibit folder: ' + folder.name)
    w = json.loads((folder/'work.json').read_text())
    assert type(w['number']) == int and w['number'] > 0
    assert not any(old['number']==w['number'] for old in works), 'Duplicate exhibit number'
    for field in ['title','english','description','intro','duration','format','video','original','project']:
        assert isinstance(w[field],str) and w[field].strip(), field
    assert isinstance(w['images'],list) and w['images'] and isinstance(w['technology'],list)
    for path in folder.rglob('*'):
        assert not path.is_symlink(), path
    for item in w.get('downloads', []):
        assert isinstance(item['label'],str) and item['label'].strip()
    released = release_assets(w,folder)
    if 'captions' in w:
        assert re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9._-]*[.]vtt',w['captions'])
        assert (folder/w['captions']).is_file()
    for file in [item['file'] for item in w.get('downloads', [])] + [w['video'], w['original'], w['project'], *w['images']] + ([w['interactive']] if w.get('interactive') else []):
        assert all(re.fullmatch(r'[a-zA-Z0-9_-][a-zA-Z0-9._-]*',segment) for segment in file.split('/')), file
        assert file!='index.html', file
        if file not in w.get('segmented',{}) and file not in released:
            assert (folder/file).is_file() and (folder/file).stat().st_size, file
    assert not (folder/'index.html').exists(), 'index.html is generated; use scene.html for your experience'
    w['slug']=folder.name
    w['id']=f"{w['number']:03}"
    w['url']='works/'+folder.name+'/'
    w['path']=folder
    works.append(w)
works.sort(key=lambda w:-w['number'])
if not works: sys.exit('No exhibits')
if dest.exists(): shutil.rmtree(dest)
shutil.copytree(root/'assets',dest/'assets')
(dest/'.nojekyll').touch()
e=escape
def icon(name):
    d={'arrow':'M5 12h14m-6-6 6 6-6 6','diag':'M5 19 19 5M6 5h13v13','play':'M7 4v16l13-8Z','back':'M19 12H5m6-6-6 6 6 6','download':'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5','close':'M5 5l14 14M19 5 5 19','full':'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6','cube':'M12 2 3 7v10l9 5 9-5V7ZM3 7l9 5 9-5m-9 5v10','prev':'M15 5l-7 7 7 7','next':'M9 5l7 7-7 7'}[name]
    return f'<svg aria-hidden="true" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" viewBox="0 0 24 24"><path d="{d}"/></svg>'
def revision(asset):
    return hashlib.sha256((root/'assets'/asset).read_bytes()).hexdigest()[:10]

def page(body,title,desc,p='./'):
    return f'''<!doctype html><html lang="zh-CN"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#090a0c"><meta name="description" content="{e(desc)}">
<title>{e(title)} · 弧光展馆</title><link rel="icon" href="{p}assets/arc.svg">
<link rel="stylesheet" href="{p}assets/style.css?v={revision('style.css')}"><script defer src="{p}assets/app.js?v={revision('app.js')}"></script></head><body>
<header class="shell"><a class="brand" href="{p}"><img src="{p}assets/arc.svg" alt="" width="42" height="40">弧光<span>ARC GALLERY</span></a>
<nav><a href="{p}" class="{'here' if p=='./' else ''}">展厅</a><a href="{p}#archive">作品索引</a><button id="about">关于</button></nav></header>
<main>{body}</main>
<footer class="shell"><span>弧光 &nbsp; / &nbsp; AI 三维数字作品展览馆</span><a href="#top">回到顶部 ↑</a></footer>
<dialog id="info"><button aria-label="关闭" class="close round">{icon('close')}</button><small>ARC GALLERY</small><h2>关于弧光</h2><p>这里收藏用 AI 辅助创作的三维影像与交互实验。每件作品都有独立展页，收录影片、创作说明与可下载的工程。</p><p>在手机上可横屏观看影片。实时场景需要支持 WebGL 2 的浏览器，性能取决于设备。</p></dialog>
</body></html>'''
def tags(w):
    return ' · '.join(e(x) for x in w['technology'])
def entry(w):
    return f'''<a class="entry" href="{w['url']}"><small>{w['id']}</small>
<img loading="lazy" src="{w['url']+w['images'][0]}" alt=""><div><strong>{e(w['title'])}</strong>
<span>{e(w['english'])}</span></div><span class="tech">{tags(w)}</span><small>{e(w['duration'])}</small>{icon('diag')}</a>'''
def shortcut(item):
    return f'''<a class="preview" href="{item['url']}" data-video="{item['url']+item['video']}"
    data-en="{e(item['english'])}" data-intro="{e(item['intro'])}" aria-current="{'true' if item is works[0] else 'false'}">
    <img src="{item['url']+item['images'][0]}" alt=""><span><small>{item['id']}</small><strong>{e(item['title'])}</strong></span>{icon('diag')}</a>'''
w=works[0]
images=''.join(f'<img class="still {"active" if i==0 else ""}" src="{item["url"]+item["images"][0]}" alt="" fetchpriority="{"high" if i==0 else "low"}">' for i,item in enumerate(works))
controls=f'''<div class="frames"><button class="round" id="prev" aria-label="上一件作品">{icon('prev')}</button>
<span aria-live="polite"><b id="num">01</b><i></i>{len(works):02}</span>
<button class="round" id="next" aria-label="下一件作品">{icon('next')}</button></div>''' if len(works)>1 else ''
body=f'''<section class="hero"><div class="art">{images}</div><div class="shell inner">
<div class="copy"><small class="eyebrow">展厅 &nbsp; / &nbsp; 共 {len(works)} 件作品</small>
<h1 aria-live="polite">{e(w['title'])}</h1><div class="latin" lang="en">{e(w['english'])}</div>
<p>{e(w['intro'])}</p><div class="actions"><a href="{w['url']}" class="btn">进入作品 {icon('arrow')}</a>
<button id="watch" class="outline">{icon('play')} 播放短片</button></div></div>
<div class="strip"><div class="previews" role="group" aria-label="直达作品">{''.join(shortcut(item) for item in works)}</div>{controls}</div></div></section>
<section class="shell archive" id="archive"><div class="sectionTitle"><h2>作品索引</h2><small>COLLECTION &nbsp; / &nbsp; {len(works):02}</small></div>
{''.join(entry(item) for item in works)}</section>
<dialog id="cinema" aria-label="{e(w['title'])}"><button class="close round" aria-label="关闭影片">{icon('close')}</button>
<video controls playsinline preload="none" poster="{w['url']+w['images'][0]}" src="{w['url']+w['video']}"></video></dialog>'''
(dest/'index.html').write_text(page(body,'AI 三维数字作品展览馆',w['intro']))
def download(w,file,label):
    release=w.get('release',{})
    if file in release.get('files',{}):
        size=release['files'][file]
        href=f"https://github.com/Micro-Xbox/ai-3d-gallery/releases/download/{release['tag']}/{file}"
    else:
        size=(w['path']/file).stat().st_size
        href=file
    value=f'{size/1e6:.1f} MB' if size>=1e6 else f'{size/1e3:.0f} KB'
    return f'<a download class="file" href="{e(href)}">{e(label)} <small>{Path(file).suffix[1:].upper()} · {value}</small>{icon("download")}</a>'
for w in works:
    out=dest/w['url']
    if w.get('segmented'):
        shutil.copytree(w['path'],out,ignore=shutil.ignore_patterns('_parts'))
        unpack_media(w['path'],out,w['segmented'])
        w['path']=out
    else:
        shutil.copytree(w['path'],out)
    inter=w.get('interactive')
    track=f'<track kind="subtitles" src="{w["captions"]}" srclang="en" label="English">' if w.get('captions') else ''
    mode=f'<button id="live" aria-pressed="false">{icon("cube")} 交互体验</button>' if inter else ''
    alt=f'<a class="solo" href="{inter}" target="_blank" rel="noopener">独立打开 {icon("diag")}</a>' if inter else ''
    stills=''.join(f'<a href="{img}" target="_blank" rel="noopener"><img loading="lazy" src="{img}" alt="{e(w["title"])} · 剧照 {i+1}"></a>' for i,img in enumerate(w['images']))
    body=f'''<article class="shell work">
    <a class="crumb" href="../../#archive">{icon('back')} 作品索引</a>
    <div class="titlerow"><h1>{e(w['title'])}</h1><small>{e(w['english'])}</small></div>
    <div id="viewer"><div class="bar"><button id="film" aria-pressed="true">{icon('play')} 影片</button>{mode}
    {alt}<button id="full" aria-label="全屏" title="全屏">{icon('full')}<span>全屏</span></button></div>
    <div class="media"><video playsinline controls preload="metadata" poster="{w['images'][0]}" src="{w['video']}">{track}</video></div></div>
    <div class="spec">{e(w['duration'])} &nbsp; · &nbsp; {e(w['format'])}</div>
    <div class="details"><section><small>EXHIBIT &nbsp; / &nbsp; {w['id']}</small>
    <h2>作品说明</h2><p>{e(w['description'])}</p><p class="tech">{tags(w)}</p></section>
    <section><h2>文件下载</h2>{download(w,w['original'],'原版影片')}{download(w,w['project'],w.get('project_label','工程文件'))}
    {''.join(download(w,item['file'],item['label']) for item in w.get('downloads', []))}
    {download(w,inter,'离线交互网页') if inter else ''}</section></div>
    <section class="stills"><h2>作品剧照</h2><div>{stills}</div></section></article>'''
    (out/'index.html').write_text(page(body,w['title']+' | '+w['english'],w['description'],'../../'))
print('Built:',', '.join(w['slug'] for w in works))
