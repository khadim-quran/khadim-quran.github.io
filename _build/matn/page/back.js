// زر رجوع عائم ثابت في المتون، وزر الرجوع في الجهاز بالمنطق نفسه (أمر د. إسلام، 31 ديسمبر):
// يغلق المفتوح أولًا (الفقاعة، ثم النافذة أو القائمة أو القلم)، فإن لم يكن شيء مفتوح رجع إلى الصفحة السابقة، وأول صفحة في التطبيق ترجع إلى الرئيسية. لا يخرج من التطبيق بضغطة واحدة.
// الطريقة: مدخل حارس في التاريخ {kbk:1} فوق صفحة المتن؛ زر الجهاز ينزل إليه فنغلق المفتوح ونعيد الحارس. التسميع له مدخله الخاص {smc:1} ويعالج رجوعه بنفسه.
(()=>{const st=document.createElement('style');st.textContent=`#kbk{position:fixed;z-index:70;top:calc(env(safe-area-inset-top,0px) + 10px);left:10px;width:44px;height:44px;margin:0;padding:0;border-radius:50%;border:1.5px solid #b48a3c;background:rgba(255,250,240,.93);color:#5a1e24;display:grid;place-items:center;box-shadow:0 4px 12px -4px rgba(0,0,0,.35);cursor:pointer;-webkit-tap-highlight-color:transparent;transition:top .2s}#kbk svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}#kbk:active{transform:scale(.94)}[data-p=night] #kbk{background:rgba(42,33,27,.93);color:#f1e3c8;border-color:#8a6a2c}@media print{#kbk{display:none}}`;document.head.appendChild(st);
 const b=document.createElement('button');b.type='button';b.id='kbk';b.setAttribute('aria-label','رُجُوع');b.title='رُجُوع';b.innerHTML='<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';document.body.appendChild(b);
 const B=document.body;
 // مكان الزر: أعلى اليسار، وإذا ظهر الشريط العلوي نزل تحته فلا يغطي البحث
 const pos=()=>{let y=0;if(B.classList.contains('ui'))['bt','tms'].forEach(i=>{const e=$(i),r=e&&getComputedStyle(e).display!=='none'&&e.getBoundingClientRect();if(r&&r.height&&r.top<120)y=Math.max(y,r.bottom)});b.style.top=y>0?`${Math.round(y+8)}px`:''};
 new MutationObserver(()=>{pos();setTimeout(pos,260)}).observe(B,{attributes:true,attributeFilter:['class']});addEventListener('resize',pos);setTimeout(pos,600);
 // إغلاق أعلى شيء مفتوح؛ يرجع 1 إن أغلق شيئًا
 const closeTop=()=>{if(window.khMnShut&&khMnShut())return 1;const h=$('mnhint');if(h){h.remove();return 1}
  if(window.NTW&&NTW.isOpen()){NTW.close();return 1}
  if($('sh').classList.contains('on')){shut();return 1}
  const m=$('mn');if(m&&!m.hidden){try{closeMenu()}catch(e){m.hidden=true}return 1}
  if(typeof edit!=='undefined'&&edit&&$('t-x')){$('t-x').click();return 1}
  return 0};
 const prev=()=>{try{const r=document.referrer&&new URL(document.referrer);return r&&r.origin===location.origin&&r.pathname!==location.pathname}catch(e){return 0}};
 const leave=n=>{if(prev()&&history.length>n)history.go(-n);else location.replace('index.html')};
 const guard=()=>{try{history.pushState({kbk:1},'')}catch(e){}};
 // الزر العائم
 b.onclick=e=>{e.stopPropagation();if(B.classList.contains('smc')){history.back();return}if(closeTop())return;leave(history.state&&history.state.kbk?2:1)};
 // زر الجهاز: لا نتصرف إلا إذا نزلنا إلى مدخل المتن نفسه (تحت الحارس)
 addEventListener('popstate',e=>{if(e.state&&(e.state.kbk||e.state.smc))return;if(B.classList.contains('smc'))return;if(closeTop()){guard();return}leave(1)});
 const arm=()=>{if(!(history.state&&history.state.kbk))guard()};
 document.readyState==='complete'?setTimeout(arm,300):addEventListener('load',()=>setTimeout(arm,300))})();
