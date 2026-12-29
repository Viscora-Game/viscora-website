document.querySelectorAll('a.oynat').forEach(o=>o.addEventListener('click',e=>{
 const y=o.dataset.yt;if(y&&!location.protocol.startsWith('http'))return;e.preventDefault();
 const m=document.createElement(y?'iframe':'video'),k=document.createElement('div');k.className='oynat';
 if(y){m.src='https://www.youtube-nocookie.com/embed/'+y+'?autoplay=1&rel=0';m.title=o.dataset.ad;m.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';m.allowFullscreen=true;m.referrerPolicy='strict-origin-when-cross-origin'}
 else{m.src=o.href;m.controls=m.autoplay=m.playsInline=true}
 k.append(m);o.replaceWith(k)}));
const D=document.querySelector('dialog');
if(D){const L=[...document.querySelectorAll('.kareler img')],R=D.querySelector('img'),B=D.querySelectorAll('button');let i=0;
 const g=n=>{i=(n+L.length)%L.length;R.src=L[i].src;R.alt=L[i].alt};
 L.forEach((m,n)=>m.parentNode.onclick=()=>{g(n);D.showModal()});B[0].onclick=()=>g(i-1);B[1].onclick=()=>g(i+1);B[2].onclick=()=>D.close();
 D.onclick=e=>{if(e.target===D)D.close()};D.onkeydown=e=>{if(e.key==='ArrowLeft')g(i-1);if(e.key==='ArrowRight')g(i+1)}}
const A=document.querySelector('.ara');
if(A){const kucuk=s=>s.toLocaleLowerCase(document.documentElement.lang),S=[...document.querySelectorAll('article>section')],yok=document.querySelector('.yok');
 A.oninput=()=>{const q=kucuk(A.value.trim());let var_=0;S.forEach(s=>{const h=s.querySelector('h2'),b=!q||kucuk(h.textContent).includes(q);let n=0;
  s.querySelectorAll('tbody tr').forEach(r=>{const o=b||kucuk(r.textContent).includes(q);r.hidden=!o;n+=o});
  const o=b||n>0||kucuk([...s.querySelectorAll('p,li')].map(x=>x.textContent).join(' ')).includes(q);s.hidden=!o;var_+=o});yok.hidden=!!var_};
 const M=[...document.querySelectorAll('.sec button')];M.forEach(b=>b.onclick=()=>{M.forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('#ekinler tbody tr').forEach(r=>r.hidden=b.dataset.m!==''&&!r.dataset.m.includes(b.dataset.m))})}

// Sigmayan tabloda saga dogru devam ettigini goster
const TB=[...document.querySelectorAll('.tablo')];
if(TB.length){const b=()=>TB.forEach(t=>{const s=t.scrollWidth-t.clientWidth>4;t.previousElementSibling.hidden=!s;t.classList.toggle('var',s&&t.scrollLeft<t.scrollWidth-t.clientWidth-8)});TB.forEach(t=>t.addEventListener('scroll',b,{passive:true}));addEventListener('resize',b);b()}

// Ana sayfa: konusan kasabalilar
const YL=document.querySelector('.yolic');
if(YL){const B=YL.querySelector('.balon'),K=[...YL.querySelectorAll('button')];
 const sec=k=>{K.forEach(x=>x.setAttribute('aria-pressed',x===k));B.children[0].textContent=k.dataset.ad;B.children[1].textContent=k.dataset.soz;
  const m=k.offsetLeft+k.offsetWidth/2,V=YL.parentNode,x=Math.max(V.scrollLeft+12,Math.min(V.scrollLeft+V.clientWidth-B.offsetWidth-12,m-B.offsetWidth/2));B.style.left=x+'px';B.style.top='auto';B.style.bottom=YL.clientHeight-k.offsetTop+8+'px';B.style.setProperty('--k',m-x+'px')};
 K.forEach(k=>k.onclick=()=>sec(k));sec(K[0]);addEventListener('resize',()=>sec(K.find(k=>k.getAttribute('aria-pressed')==='true')))}
// Dogdugun ay
const SN=document.querySelector('.sonuc');
if(SN){const [R,P,G]=SN.children,A=[...document.querySelectorAll('.aylar button')],yaz=G.textContent;let m='';
 A.forEach(b=>b.onclick=()=>{A.forEach(x=>x.setAttribute('aria-pressed',x===b));const d=k=>k.replace('{ay}',b.textContent).replace('{is}',b.dataset.is);
  P.textContent=d(SN.dataset.kalip);m=d(SN.dataset.paylas);R.className=b.dataset.r?'iki':'';R.style.backgroundPosition=-128*b.dataset.n+'px 0';SN.classList.remove('acik');void SN.offsetWidth;SN.classList.add('acik');G.hidden=false;G.textContent=yaz});
 G.onclick=async()=>{const u=location.origin+location.pathname;try{if(navigator.share)await navigator.share({text:m,url:u});else{await navigator.clipboard.writeText(m+' '+u);G.textContent=G.dataset.tamam}}catch{}}}
