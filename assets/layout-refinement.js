(()=>{const header=document.querySelector('header.top');if(!header)return;const size=()=>{const h=header.getBoundingClientRect().height;document.documentElement.style.setProperty('--header-height',h+'px');document.documentElement.style.setProperty('--anchor-inset',(h+48)+'px')};size();new ResizeObserver(size).observe(header);document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id==='#')return;const target=document.getElementById(id.slice(1));if(!target)return;e.preventDefault();window.scrollTo({top:Math.max(0,window.scrollY+target.getBoundingClientRect().top-(document.body.classList.contains('learn-page')?header.getBoundingClientRect().height+20:0)),behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});history.replaceState(null,'',id)}))})();

// The same menu works on the homepage and Shop & Media.
(()=>{
 const header=document.querySelector('header.top');
 const nav=header?.querySelector('nav');
 if(!nav)return;
 nav.id=nav.id||'primaryNavigation';
 let button=header.querySelector('.menu-toggle');
 if(!button){button=document.createElement('button');button.type='button';button.className='menu-toggle';header.insertBefore(button,nav)}
 button.setAttribute('aria-controls',nav.id);
 const setOpen=open=>{nav.classList.toggle('is-open',open);button.setAttribute('aria-expanded',String(open));button.textContent=open?'CLOSE −':'MENU +'};
 const close=()=>setOpen(false);
 close();
 button.addEventListener('click',()=>setOpen(button.getAttribute('aria-expanded')!=='true'));
 nav.addEventListener('click',event=>{if(event.target.closest('a'))close()});
 document.addEventListener('click',event=>{if(!header.contains(event.target))close()});
 document.addEventListener('keydown',event=>{if(event.key==='Escape'&&button.getAttribute('aria-expanded')==='true'){close();button.focus()}});
 window.addEventListener('hashchange',close);
 window.addEventListener('pageshow',close);
 matchMedia('(max-width:770px)').addEventListener('change',close);
})();
