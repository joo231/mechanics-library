
(function(){
  const KEY='ml-compare';
  const read=()=>{try{return JSON.parse(localStorage.getItem(KEY)||'[]')}catch{return[]}};
  const write=(list)=>{localStorage.setItem(KEY,JSON.stringify(list.slice(0,2)));render()};
  function render(){
    const tray=document.getElementById('compare-tray'); if(!tray) return;
    const list=read(); if(!list.length){tray.hidden=true;return}
    tray.hidden=false;
    tray.innerHTML='<div><strong>Сравнение</strong> '+list.map(i=>'<a class="compare-chip" href="'+i.url+'">'+i.title+'</a>').join(' · ')+
      (list.length===2?' <button type="button" class="btn tiny" id="compare-open">Рядом</button>':'')+
      ' <button type="button" class="btn tiny ghost" id="compare-clear">Очистить</button></div>';
    const c=document.getElementById('compare-clear'); if(c) c.onclick=()=>write([]);
    const o=document.getElementById('compare-open'); if(o) o.onclick=()=>{const [a,b]=read(); if(a) window.open(a.url,'_blank'); if(b) setTimeout(()=>window.open(b.url,'_blank'),200)};
  }
  function bindCompare(){
    document.querySelectorAll('[data-compare]').forEach(btn=>{
      btn.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();
        const item={title:btn.getAttribute('data-title')||'Карточка',url:btn.getAttribute('data-url')||'#'};
        const list=read().filter(x=>x.url!==item.url); list.push(item); write(list); btn.classList.add('is-on');
      });
    });
  }
  function initSignal(){
    const root=document.getElementById('signal-lab'); if(!root) return;
    const warn=root.querySelector('[data-warn]'), hit=root.querySelector('[data-hit]');
    const lag=root.querySelector('#signal-lag'), lagOut=root.querySelector('#signal-lag-out'), log=root.querySelector('[data-log]');
    let armed=false, at=0;
    const sync=()=>{lagOut.textContent=lag.value+' мс'}; lag.addEventListener('input',sync); sync();
    warn.onclick=()=>{armed=true;at=performance.now();log.textContent='Намёк дан. Ждём удар…'};
    hit.onclick=()=>{
      if(!armed){log.textContent='Сначала дайте намёк — иначе удар внезапный.';return}
      const d=Math.round(performance.now()-at); armed=false;
      log.textContent=d<Number(lag.value)?('Удар через '+d+' мс. Слишком рано.'):('Удар через '+d+' мс. Окно честное.');
    };
  }
  function initShelf(){
    const track=document.querySelector('[data-shelf-slider]'); if(!track) return;
    const prev=document.querySelector('[data-shelf-prev]'), next=document.querySelector('[data-shelf-next]');
    const step=()=>Math.min(track.clientWidth*0.8,320);
    if(prev) prev.onclick=()=>track.scrollBy({left:-step(),behavior:'smooth'});
    if(next) next.onclick=()=>track.scrollBy({left:step(),behavior:'smooth'});
  }
  document.addEventListener('DOMContentLoaded',()=>{
    if(!document.getElementById('compare-tray')){
      const t=document.createElement('div'); t.id='compare-tray'; t.className='compare-tray'; t.hidden=true; document.body.appendChild(t);
    }
    bindCompare(); render(); initSignal(); initShelf();
  });
})();
