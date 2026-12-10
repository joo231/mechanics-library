
(function(){
  document.querySelectorAll('[data-slider]').forEach(root=>{
    const track=root.querySelector('[data-track]');
    const prev=root.querySelector('[data-prev]');
    const next=root.querySelector('[data-next]');
    if(!track) return;
    const step=()=>Math.min(track.clientWidth*0.85,320);
    if(prev) prev.onclick=()=>track.scrollBy({left:-step(),behavior:'smooth'});
    if(next) next.onclick=()=>track.scrollBy({left:step(),behavior:'smooth'});
  });
})();
