// Enhance native scroll-snap artwork with controls; never auto-advance.
(() => {
  document.querySelectorAll('.mf-cover-carousel').forEach(carousel => {
    const track=carousel.querySelector('.mf-cover-track');
    const slides=[...carousel.querySelectorAll('.mf-cover-slide')];
    const controls=carousel.querySelector('.mf-cover-controls');
    if(!track || slides.length<2 || !controls)return;
    const dots=[...controls.querySelectorAll('[data-cover-index]')];
    const status=controls.querySelector('.mf-cover-status');
    const current=()=>Math.max(0,Math.min(slides.length-1,Math.round(track.scrollLeft/track.clientWidth)));
    function update(){
      const index=current();
      dots.forEach((dot,i)=>dot.setAttribute('aria-pressed',String(i===index)));
      status.textContent=(index===0?'FRONT':'BACK')+' / '+(index+1)+' OF '+slides.length;
    }
    function show(index){
      index=(index+slides.length)%slides.length;
      track.scrollTo({left:index*track.clientWidth,behavior:window.matchMedia('(prefers-reduced-motion:reduce)').matches?'instant':'smooth'});
    }
    controls.addEventListener('click',event=>{
      const button=event.target.closest('button');
      if(!button)return;
      if(button.hasAttribute('data-cover-index'))show(Number(button.dataset.coverIndex));
      else if(button.hasAttribute('data-cover-step'))show(current()+Number(button.dataset.coverStep));
    });
    track.addEventListener('keydown',event=>{
      if(event.key!=='ArrowLeft' && event.key!=='ArrowRight')return;
      event.preventDefault();show(current()+(event.key==='ArrowRight'?1:-1));
    });
    track.addEventListener('scroll',update,{passive:true});
    controls.hidden=false;update();
  });
})();
