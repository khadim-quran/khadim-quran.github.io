// مشاركة بطاقة الترحيب صورةً: البطاقة وحدها، بختم الشيخ، واسم البرنامج ورابطه. تعمل بلغات البرنامج الخمس
(()=>{const D=document,LG=(D.documentElement.lang||'ar').slice(0,2),RT=LG==='ar'||LG==='ur';
const W={ar:{lb:'اختر من مكتبة البطاقات',b:'شارك البطاقة',t:'شارك البطاقة',s:'احفظ الصورة',w:'واتساب',c:'انسخ النص',x:'إغلاق',ok:'تم النسخ',by:'الشيخ مصطفى فتحي صقر',app:'خادم القرآن الكريم'},
en:{lb:'Choose from the card library',b:'Share this card',t:'Share this card',s:'Save image',w:'WhatsApp',c:'Copy text',x:'Close',ok:'Copied',by:'Sheikh Mustafa Fathi Saqr',app:'Khadim al-Quran'},
ur:{lb:'کارڈز کی لائبریری سے منتخب کریں',b:'کارڈ شیئر کریں',t:'کارڈ شیئر کریں',s:'تصویر محفوظ کریں',w:'واٹس ایپ',c:'متن کاپی کریں',x:'بند کریں',ok:'کاپی ہو گیا',by:'شیخ مصطفیٰ فتحی صقر',app:'خادم القرآن الکریم'},
fr:{lb:'Choisir dans la bibliothèque de cartes',b:'Partager cette carte',t:'Partager cette carte',s:'Enregistrer l’image',w:'WhatsApp',c:'Copier le texte',x:'Fermer',ok:'Copié',by:'Cheikh Mustafa Fathi Saqr',app:'Khadim al-Quran'},
id:{lb:'Pilih dari perpustakaan kartu',b:'Bagikan kartu ini',t:'Bagikan kartu ini',s:'Simpan gambar',w:'WhatsApp',c:'Salin teks',x:'Tutup',ok:'Tersalin',by:'Syaikh Mustafa Fathi Saqr',app:'Khadim al-Quran'}}[LG]||{};
const HOST='khadim-quran.github.io',URL_='https://'+HOST+'/'+(LG==='ar'?'':LG+'.html');
const lab=c=>String(c.r||'').replace(/\s*\(\s*\d+\D+\d+\s*\)\s*$/,'').trim(),mine=c=>c.k==='s'||c.k==='g';
const img=s=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=j;i.src=s});
const IW=1080,WINE='#6a2a33',GOLD='#b08a3e',INK='#1e2a24';
// أشكال الصورة: فاتحة، نبيتية، خضراء
const PL=[{b:['#fffdf6','#fbf3e2'],x:'#f6eedf',xs:'#c5a86a',s:'#5b5348',l:'#5b6b60',u:'#8a6a2c'},{WINE:'#f3d589',GOLD:'#d9b45f',INK:'#fdf4df',b:['#7a323d','#4b1a23'],x:'#ffffff17',xs:'#d9b45f99',s:'#f1dfc4',l:'#f1dfc4',u:'#f3d589'},{WINE:'#f3d589',GOLD:'#d9b45f',INK:'#fdf4df',b:['#1d6147','#0f3a29'],x:'#ffffff17',xs:'#d9b45f99',s:'#dcebdf',l:'#dcebdf',u:'#f3d589'}],W0={WINE,GOLD,INK};
async function draw(c,title,pal){const P=PL[pal]||PL[0],{WINE,GOLD,INK}={...W0,...P};
 const F='"SheikhText",Amiri,serif',UI=getComputedStyle(D.body).fontFamily,QF='"QBrk","KhadimHafs","BaqQuran","Amiri Quran",serif',B=LG==='ur'?UI:F;
 const v=c.k==='v',QT=v?QF:B,wt=c.k==='h'?700:400;
 await Promise.all([D.fonts.load(wt+' 60px '+QT,c.x),D.fonts.load('60px '+QF,'﴿﴾'),D.fonts.load('700 60px '+B,title+W.app),D.fonts.load('400 40px '+UI,c.tr||W.by),D.fonts.load('700 40px '+UI,W.by)].map(p=>p.catch(()=>{})));
 const sl=await img(mine(c)?'seal-m.webp':'icon-512.png'),cv=D.createElement('canvas'),g=cv.getContext('2d');cv.width=IW;cv.height=1350;
 const fit=(t,font,w)=>{g.font=font;const o=[];let l='';for(const p of t.split(/\s+/)){const n=l?l+' '+p:p;if(l&&g.measureText(n).width>w){o.push(l);l=p}else l=n}if(l)o.push(l);
  // سطر أخير فيه كلمة واحدة: تنزل معها كلمة من السطر الذي قبله
  if(o.length>1&&!/\s/.test(o[o.length-1])){const a=o[o.length-2].split(' ');if(a.length>3){const z=a.pop();o[o.length-2]=a.join(' ');o[o.length-1]=z+' '+o[o.length-1]}}return o};
 const S=mine(c)?300:190,top=96,ty=top+S+(LG==='ur'?68:54),head=top+S+(LG==='ur'?122:94),foot=1350-252,tw=IW-2*150;
 const q=v?'﴿'+c.x+'﴾':c.x,lh=v?1.95:LG==='ur'?2.15:RT?1.62:1.42,sub=lab(c);
 let z=v?68:74,L,TL=[],TT=[],H;
 for(;z>=30;z-=2){const tz=Math.max(30,z*.56);TT=c.t?fit(c.t,`700 ${z*1.05}px ${B}`,tw):[];L=q.split('\n').flatMap(s=>fit(s,`${wt} ${z}px ${QT}`,tw));TL=c.tr?fit(c.tr,`400 ${tz}px ${UI}`,tw):[];
  H=TT.length*z*lh+L.length*z*lh+(TL.length?26+TL.length*tz*(LG==='ur'?2:1.5):0);if(H<=foot-head-(sub?170:110))break}
 const tz=Math.max(30,z*.56),bg=g.createLinearGradient(0,0,0,1350);bg.addColorStop(0,P.b[0]);bg.addColorStop(1,P.b[1]);g.fillStyle=bg;g.fillRect(0,0,IW,1350);
 const box=(x,y,w,h,r)=>{g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()};
 g.strokeStyle=WINE;g.lineWidth=10;box(30,30,1020,1290,44);g.stroke();g.strokeStyle=GOLD;g.lineWidth=4;box(46,46,988,1258,32);g.stroke();g.lineWidth=1.500;box(56,56,968,1238,24);g.stroke();
 g.textAlign='center';g.textBaseline='middle';const X=IW/2;
 const star=(x,y,r,col)=>{g.save();g.translate(x,y);g.strokeStyle=col;g.fillStyle=col;g.lineWidth=r*.09;for(const a of[0,Math.PI/4]){g.save();g.rotate(a);g.strokeRect(-r*.68,-r*.68,r*1.36,r*1.36);g.restore()}g.beginPath();g.arc(0,0,r*.3,0,7);g.fill();g.restore()};
 for(const[x,y]of[[104,104],[976,104],[104,1246],[976,1246]])star(x,y,24,GOLD);
 const line=(t,y,font,col,d)=>{g.font=font;g.fillStyle=col;g.direction=d||(RT?'rtl':'ltr');g.fillText(t,X,y)};
 g.save();g.shadowColor='#3b1a1f66';g.shadowBlur=26;g.shadowOffsetY=10;if(mine(c))g.drawImage(sl,X-S/2,top,S,S);else{box(X-S/2,top,S,S,42);g.fill();g.clip();g.shadowColor='transparent';g.drawImage(sl,X-S/2,top,S,S)}g.restore();
 const hf=`700 ${LG==='ur'?44:RT?58:48}px ${B}`;line(title,ty,hf,WINE);const hw=g.measureText(title).width/2+52;star(X-hw,ty,19,GOLD);star(X+hw,ty,19,GOLD);
 const pad=36,bh=H+2*pad,room=foot-head-(sub?66:0),y0=head+14+Math.max(0,(room-bh-14)/2);
 g.fillStyle=P.x;box(104,y0,872,bh,34);g.fill();g.strokeStyle=P.xs;g.lineWidth=2.500;g.stroke();
 let y=y0+pad;for(const t of TT){line(t,y+z*lh/2,`700 ${z*1.05}px ${B}`,WINE);y+=z*lh}for(const t of L){line(t,y+z*lh/2,`${wt} ${z}px ${QT}`,c.k==='h'?WINE:INK,/[\u0600-\u06ff]/.test(q)?'rtl':0);y+=z*lh}
 if(TL.length){y+=26;for(const t of TL){const k=tz*(LG==='ur'?2:1.5);line(t,y+k/2,`400 ${tz}px ${UI}`,P.s);y+=k}}
 if(sub)line(sub,y0+bh+44,`700 ${LG==='ur'?32:38}px ${B}`,P.l);
 g.strokeStyle=GOLD;g.lineWidth=2;g.beginPath();g.moveTo(X-230,foot+18);g.lineTo(X-26,foot+18);g.moveTo(X+26,foot+18);g.lineTo(X+230,foot+18);g.stroke();star(X,foot+18,13,GOLD);
 line(mine(c)?W.by:W.app,foot+(LG==='ur'?70:62),`700 ${LG==='ur'?34:RT?46:40}px ${B}`,WINE);
 const a=mine(c)?W.app:'';line(a?a:HOST,foot+(LG==='ur'?124:112),a?`700 ${LG==='ur'?28:34}px ${B}`:'600 28px '+UI,P.s,a?0:'ltr');
 if(a)line(HOST,foot+(LG==='ur'?168:154),'600 26px '+UI,P.u,'ltr');
 return new Promise((r,j)=>cv.toBlob(b=>b?r(new File([b],'khadim-quran-card.jpg',{type:'image/jpeg'})):j(),'image/jpeg',.93))}
// رقم ثابت لكل بطاقة من نصها، ورابط يفتحها في مكتبة البطاقات
const cid=c=>{let h=5381;for(const x of c.k+c.x)h=(h*33^x.codePointAt(0))>>>0;return h.toString(36)},curl=i=>URL_+'#card='+i;
const words=(c,t,u)=>[t,(c.t?c.t+': ':'')+(c.k==='v'?'﴿'+c.x+'﴾':c.x)+(c.tr?'\n'+c.tr:''),mine(c)?W.by:lab(c),W.app+'\n'+(u||URL_)].filter(Boolean).join('\n\n');
const cap=(c,t,u)=>(mine(c)?t+'\n'+W.by+'\n\n':'')+W.app+'\n'+(u||URL_);
function sheet(f,T){const u=URL.createObjectURL(f),d=D.createElement('div');d.className='khs';d.dir=RT?'rtl':'ltr';d.setAttribute('role','dialog');d.setAttribute('aria-label',W.t);
 d.innerHTML=`<div><img src="${u}" alt=""><p><a class="btn" download="khadim-quran-card.jpg" href="${u}">${W.s}</a><a class="btn alt" target="_blank" rel="noopener" href="https://wa.me/?text=${encodeURIComponent(T)}">${W.w}</a><button type="button" class="btn alt k1">${W.c}</button><button type="button" class="btn alt k2">${W.x}</button></p></div>`;
 D.body.append(d);const cl=()=>{d.remove();removeEventListener('keydown',k,true);URL.revokeObjectURL(u)},k=e=>{if(e.key==='Escape'){e.stopPropagation();cl()}};addEventListener('keydown',k,true);
 d.onclick=e=>{if(e.target===d||e.target.closest('.k2'))cl();const b=e.target.closest('.k1');if(b)navigator.clipboard.writeText(T).then(()=>{b.textContent=W.ok}).catch(()=>{})}}
const st=D.createElement('style');st.textContent=`.cdq.cdh{direction:rtl}html:is([lang=en],[lang=fr],[lang=id]) .cdov.cdnew .cdq:not(.ay){line-height:1.6!important;font-size:clamp(17px,4.6vw,20px)!important}.cdov.cdnew .cdr{margin-bottom:0!important}.cdov.cdnew .cdbtns{flex-wrap:wrap;margin-top:12px!important}.cdov.cdnew .cdbtns .cds{flex:1 0 100%!important;display:flex;align-items:center;justify-content:center;gap:9px;min-height:46px!important;border-radius:23px!important;font-size:17.5px!important}.cds svg{width:21px;height:21px;flex:none}.cds[aria-busy=true]{opacity:.65}
.cdov.cdnew .cdbtns .cdn,.cdov.cdnew .cdbtns .cdc{flex:1 1 0!important;min-width:0!important;padding:3px 8px!important}.cdnew .cdi.cdsl{width:104px!important;height:104px!important;margin:-6px auto 4px!important;box-shadow:none!important}.cdnew .cdi.cdsl img{width:104px!important;height:104px!important;filter:drop-shadow(0 3px 6px #3b1a1f55)}
.khs{position:fixed;inset:0;z-index:90;background:#1a0d0dcc;display:grid;place-items:center;padding:14px;overflow:auto}.khs>div{width:min(420px,100%);background:var(--paper,#fffdf6);border-radius:18px;padding:12px}.khs img{display:block;width:100%;max-height:66vh;object-fit:contain;border-radius:10px}.khs p{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0 0}.khs .btn{margin:0!important;min-height:44px;display:grid;place-items:center;text-align:center;text-decoration:none}`;
D.head.append(st);
const IC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3.500M7.500 7.500 12 3l4.500 4.500M5 12v7.500h14V12"/></svg>';
function share(b,p,T,C){let file=null;p.then(f=>file=f).catch(()=>{});
 b.onclick=async()=>{b.setAttribute('aria-busy','true');try{const f=file||await p,o={files:[f],text:C};
   if(navigator.canShare&&navigator.canShare(o)&&matchMedia('(pointer:coarse)').matches){try{await navigator.share(o)}catch(e){if(e.name!=='AbortError')sheet(f,T)}}else sheet(f,T)}
  catch(e){if(navigator.share)navigator.share({text:T}).catch(()=>{});else open('https://wa.me/?text='+encodeURIComponent(T))}b.removeAttribute('aria-busy')}}
// بطاقة التهنئة بالمناسبة: g = {t: العنوان، l: السطور، c: [لون أعلى، لون أسفل، ذهبي]، top وlow: رسمتان SVG}
async function greet(g0){const ref=(g0.l.find(t=>t[0]==='~')||'').slice(1),LN=g0.l.filter(t=>t[0]!=='~');const UI=getComputedStyle(D.body).fontFamily,B=LG==='ur'?UI:'"SheikhText",Amiri,serif',[a,b,gold]=g0.c,X=IW/2,IH=1350;
 await Promise.all([D.fonts.load('700 90px '+B,g0.t+W.app),D.fonts.load('400 60px '+B,g0.t+g0.l.join(''))].map(p=>p.catch(()=>{})));
 const sv=(vb,w,h,x)=>img('data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}" width="${w}" height="${h}">${x}</svg>`));
 const[sl,tp,lo]=await Promise.all([img('seal.webp'),sv('0 0 360 52',930,134,g0.top),sv('0 60 360 100',984,273,g0.low)]);
 const cv=D.createElement('canvas'),g=cv.getContext('2d');cv.width=IW;cv.height=IH;
 const box=(x,y,w,h,r)=>{g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()};
 g.fillStyle='#fbf3e2';g.fillRect(0,0,IW,IH);const q=g.createLinearGradient(0,30,0,IH);q.addColorStop(0,a);q.addColorStop(1,b);
 g.save();box(30,30,1020,1290,44);g.fillStyle=q;g.fill();g.clip();const gl=g.createRadialGradient(X,400,60,X,400,520);gl.addColorStop(0,'#ffffff2e');gl.addColorStop(1,'#ffffff00');g.fillStyle=gl;g.fillRect(0,0,IW,IH);g.drawImage(lo,48,1031);g.restore();
 g.strokeStyle=gold;g.lineWidth=5;box(48,48,984,1254,32);g.stroke();g.lineWidth=1.500;box(60,60,960,1230,24);g.stroke();g.drawImage(tp,75,g0.y||50);
 for(const[x,y,z]of[[150,330,17],[210,470,10],[140,600,13],[930,330,17],[870,470,10],[940,600,13]]){g.beginPath();for(let i=0;i<8;i++){const r=i%2?z*.34:z,t=i*Math.PI/4;g.lineTo(x+r*Math.sin(t),y-r*Math.cos(t))}g.closePath();g.fillStyle=gold;g.fill()}
 g.save();g.shadowColor='#00000066';g.shadowBlur=34;g.shadowOffsetY=12;g.drawImage(sl,X-185,212,370,370);g.restore();
 g.textAlign='center';g.textBaseline='middle';g.direction=RT?'rtl':'ltr';
 const line=(t,y,z,w,col,max)=>{do{g.font=`${w} ${z}px ${B}`;z-=2}while(g.measureText(t).width>max&&z>24);g.fillStyle=col;g.fillText(t,X,y)};
 line(g0.t,LG==='ur'?704:692,LG==='ur'?92:RT?128:104,700,gold,860);
 g.strokeStyle=gold;g.lineWidth=2.500;g.beginPath();g.moveTo(X-210,796);g.lineTo(X-22,796);g.moveTo(X+22,796);g.lineTo(X+210,796);g.stroke();g.save();g.translate(X,796);g.rotate(Math.PI/4);g.fillStyle=gold;g.fillRect(-8,-8,16,16);g.restore();
 let lz=LG==='ur'?46:RT?62:50;for(;lz>30;lz-=2){g.font=`400 ${lz}px ${B}`;if(LN.every(t=>g.measureText(t).width<=850))break}if(ref)line(ref,LG==='ur'?1078:1052,LG==='ur'?30:RT?38:32,400,gold,700);LN.forEach((t,i)=>line(t,880+i*(LG==='ur'?104:88),lz,400,'#fdf1d3',850));
 line(W.app,1186,LG==='ur'?38:RT?52:46,700,gold,800);g.direction='ltr';g.font='600 30px '+UI;g.fillStyle='#fdf1d3';g.fillText(HOST,X,1246);
 return new Promise((r,j)=>cv.toBlob(b=>b?r(new File([b],'khadim-quran-card.jpg',{type:'image/jpeg'})):j(),'image/jpeg',.93))}
window.khGreet=(b,g)=>{const x=[g.t,...g.l.map(t=>t.replace('~',''))].join('\n')+'\n\n'+W.app+'\n'+URL_;share(b,greet(g),x,x)};window.khGreetDraw=greet;
window.khCard=ov=>{const c=window._cd,r=ov&&ov.querySelector('.cdbtns');if(!c||!r)return;let b=r.querySelector('.cds');
 if(!b){b=D.createElement('button');b.type='button';b.className='btn cds';b.innerHTML=IC+'<span></span>';b.lastChild.textContent=W.b;r.prepend(b);r.querySelector('.cdc').classList.add('alt')}
 const t=ov.querySelector('.cdt').textContent.replace(/۞/g,'').trim();
 // الصورة تُجهَّز مع ظهور البطاقة، فتُفتح المشاركة فور الضغط (آيفون لا يسمح بالانتظار بعد الضغط)
 share(b,draw(c,t),words(c,t,curl(cid(c))),cap(c,t,curl(cid(c))));
 if(window.khCards&&!r.querySelector('.cdl')){const l=D.createElement('button');l.type='button';l.className='btn alt cdl';l.textContent=W.lb;l.onclick=()=>{ov.querySelector('.cdx').click();khCards(cid(window._cd))};r.append(l)}};
window.khC={draw,share,words,cap,lab,id:cid,url:curl,W,get IC(){return IC}};
window.khCardDraw=draw;
// التطبيق المثبّت لا يُعاد فتحه من البداية: من رجع إليه بعد نصف ساعة وهو في الرئيسية يُرحَّب به من جديد
{let h=0;D.addEventListener('visibilitychange',()=>{if(D.hidden){h=Date.now();return}if(h&&Date.now()-h>18e5&&D.querySelector('#app .hg')&&!D.querySelector('.cdov,.setov,.dlg,.wg0,.win,.lvo'))showCard(false);h=0})}
const o=D.querySelector('.cdov');if(o)khCard(o)})();
