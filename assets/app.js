'use strict';
const find = s => document.querySelector(s);
find('#about').onclick = () => find('#info').showModal();
for(const modal of document.querySelectorAll('dialog')){
  modal.querySelector('.close').onclick=()=>modal.close();
  modal.onclick=e=>{
    const r=modal.getBoundingClientRect();
    if(e.clientX<r.left||e.clientX>r.right||e.clientY>r.bottom||e.clientY<r.top)modal.close()};
  modal.onclose=()=>modal.querySelector('video')?.pause();
}
if(find('.hero')){
  const shots=Array.from(document.querySelectorAll('.still'));
  const previews=Array.from(document.querySelectorAll('.preview'));
  const cinema=find('#cinema'),player=cinema.querySelector('video');
  let pos=0;
  function change(by){
    pos=(pos+shots.length+by)%shots.length;
    const work=previews[pos],title=work.querySelector('strong').textContent;
    find('.copy h1').textContent=title;
    find('.latin').textContent=work.dataset.en;
    find('.copy p').textContent=work.dataset.intro;
    find('.btn').href=work.href;
    player.src=work.dataset.video;
    player.poster=work.querySelector('img').src;
    cinema.setAttribute('aria-label',title);
    previews.forEach((a,i)=>a.setAttribute('aria-current',String(i===pos)));
    const rail=work.parentElement;
    rail.scrollLeft=work.offsetLeft-(rail.clientWidth-work.offsetWidth)/2;
    shots.forEach((s,i)=>s.classList.toggle('active',i===pos));
    find('#num').textContent=String(pos+1).padStart(2,'0');
  }
  if(shots.length>1){
    find('#prev').onclick=()=>change(-1);
    find('#next').onclick=()=>change(1);
    document.addEventListener('keydown',e=>{
      if(!find('dialog[open]')&&['ArrowLeft','ArrowRight'].includes(e.key))change(e.key==='ArrowLeft'?-1:1);
    });
    let start;
    find('.hero').addEventListener('touchstart',e=>{start=e.target.closest('.previews')||e.touches.length!==1?null:e.touches[0]},{passive:true});
    find('.hero').addEventListener('touchend',e=>{
      if(!start)return;
      const dx=e.changedTouches[0].clientX-start.clientX,dy=e.changedTouches[0].clientY-start.clientY;
      if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy)*1.7)change(dx<0?1:-1);
      start=null;
    });
  }
  find('#watch').onclick=()=>{
    find('#cinema').showModal();
    find('video').play().catch(()=>{});
  };
}
if(find('#viewer')){
  const viewer=find('#viewer'), live=find('#live'), film=find('#film'), video=find('video'), media=find('.media');
  function show(interactive){
    video.pause();
    if(live)live.setAttribute('aria-pressed',String(interactive));
    film.setAttribute('aria-pressed',String(!interactive));
    if(interactive){
      const frame=document.createElement('iframe');
      frame.src=find('.solo').href;
      frame.title='交互式三维场景';
      frame.allow='fullscreen; autoplay';
      frame.allowFullscreen=true;
      media.replaceChildren(frame);
      viewer.scrollIntoView({block:"center",behavior:"instant"});
    }else media.replaceChildren(video);
  }
  film.onclick=()=>{if(!media.contains(video))show(false);video.play().catch(()=>{})};
  if(live)live.onclick=()=>{if(!find('iframe'))show(true)};
  const full=find('#full');
  function refresh(){
    const label=document.fullscreenElement||document.body.classList.contains('expanded')?'退出全屏':'全屏';
    full.title=label;full.setAttribute('aria-label',label);full.querySelector('span').textContent=label;
  }
  full.onclick=async()=>{
    if(document.fullscreenElement)return document.exitFullscreen();
    if(document.body.classList.contains('expanded'))document.body.classList.remove('expanded');
    else if(media.contains(video)&&video.webkitEnterFullscreen&&video.readyState>=1){
      try{video.webkitEnterFullscreen();return}catch{}
      document.body.classList.add('expanded');
    }else{
      try{await viewer.requestFullscreen()}catch{document.body.classList.add('expanded')}
    }
    refresh();
  };
  document.addEventListener('fullscreenchange',refresh);
  document.addEventListener('keydown',e=>{if(e.key==='Escape'){document.body.classList.remove('expanded');refresh()}});
  if(location.hash==='#interactive'&&live)show(true);
}
