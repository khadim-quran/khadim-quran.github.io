# -*- coding: utf-8 -*-
"""زرّا تكبير الخط وتصغيره في البرنامج كله (طلب د. إسلام، 25 ديسمبر 2026)، بنفس شكل درس الاستفهام في «الكتب».
python3 _build/fz/fz_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build، فيصل للفرنسية والإندونيسية من الإنجليزية)
الزران يغيّران نفس إعداد «حجم الخط» في الإعدادات (khadim-fz بدرجاته الأربع) وينادِيان khFz، فيكبر كل شيء يتبع --fz.
مكانهما: آخر كل شريط علوي ‎.top‎ في الصفحات، وشريط الصفحة الرئيسية ‎.hbar‎. المصحف والروايات لهما زر «تكبير» خاص بهما."""
import sys, re
S = sys.argv[1] if len(sys.argv) > 1 else '.'
CSS = '''.khfz{flex:none;display:inline-flex;align-items:center;height:42px;margin-inline-start:auto;border-radius:21px;border:1.5px solid #c9a85a;background:linear-gradient(180deg,#fffdf7,#f4ead3);box-shadow:inset 0 1px 0 #fff,0 3px 8px -5px rgba(90,60,10,.55);overflow:hidden;direction:rtl}
.khfz button{display:inline-flex;align-items:flex-end;gap:1px;height:100%;min-height:0;margin:0;padding:0 10px;border:0;border-radius:0;background:none;box-shadow:none;color:#1e5640;font:700 20px/1 "SheikhText","Amiri",serif;cursor:pointer}
.khfz button b{line-height:1;padding-bottom:9px}.khfz button b.s{font-size:15px;padding-bottom:11px}
.khfz svg{width:15px;height:15px;margin-bottom:20px;flex:none}.khfz svg circle{fill:url(#khfzg)}.khfz svg path{stroke:#fff;stroke-width:1.7;stroke-linecap:round;fill:none}
.khfz i{width:1px;height:22px;background:#d9c38e}.khfz button:active{background:rgba(201,168,90,.18)}.khfz button:focus-visible{outline:2px solid #1e5640;outline-offset:-3px}
.hbar .khfz{margin-inline-start:0}'''
JS = r'''(()=>{const S=[.88,1,1.12,1.25],lg=(document.documentElement.lang||'ar').slice(0,2),T={ar:['تصغير الخط','تكبير الخط','حَجْمُ الْخَطّ','أ'],ur:['متن چھوٹا کریں','متن بڑا کریں','متن کا سائز','ا'],en:['Smaller text','Larger text','Text size','A'],fr:['Réduire le texte','Agrandir le texte','Taille du texte','A'],id:['Perkecil teks','Perbesar teks','Ukuran teks','A']}[lg]||['تصغير الخط','تكبير الخط','حَجْمُ الْخَطّ','أ'];
const get=()=>{try{return +localStorage.getItem('khadim-fz')||1}catch(e){return 1}};
const H=`<span class="khfz" role="group" aria-label="${T[2]}"><button type="button" data-khfz="-1" aria-label="${T[0]}" title="${T[0]}"><b class="s">${T[3]}</b><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7.2"/><path d="M4.6 8h6.8"/></svg></button><i aria-hidden="true"></i><button type="button" data-khfz="1" aria-label="${T[1]}" title="${T[1]}"><b>${T[3]}</b><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7.2"/><path d="M4.6 8h6.8M8 4.6v6.8"/></svg></button></span>`;
document.body.insertAdjacentHTML('afterbegin','<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="khfzg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3c47c"/><stop offset="1" stop-color="#a8843c"/></linearGradient></defs></svg>');
const add=()=>document.querySelectorAll('.top:not(.qtop),.hbar').forEach(t=>{if(!t.querySelector(':scope>.khfz')&&!(t.classList.contains('hbar')&&t.parentElement&&t.parentElement.querySelector('.khfz')))t.insertAdjacentHTML('beforeend',H)});
add();new MutationObserver(add).observe(document.body,{childList:true,subtree:true});
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-khfz]');if(!b)return;let i=S.findIndex(x=>Math.abs(x-get())<.01);if(i<0)i=1;i=Math.max(0,Math.min(S.length-1,i+(+b.dataset.khfz)));try{localStorage.setItem('khadim-fz',S[i])}catch(x){}
 if(window.khFz)khFz();else document.documentElement.style.setProperty('--fz',S[i]);document.querySelectorAll('[data-fz]').forEach(x=>x.setAttribute('aria-pressed',Math.abs(+x.dataset.fz-S[i])<.01))})})();'''
for f in ['index.html', 'en.html', 'ur.html']:
    p = S + '/' + f
    x = open(p, encoding='utf-8', newline='').read()
    x = re.sub(r'<style id="khfzcss">.*?</style>', '', x, flags=re.S)
    x = re.sub(r'<script id="khfzjs">.*?</script>', '', x, flags=re.S)
    k = x.index('</head>'); x = x[:k] + '<style id="khfzcss">' + CSS + '</style>' + x[k:]
    k = x.rindex('</body>'); x = x[:k] + '<script id="khfzjs">' + JS + '</script>' + x[k:]
    open(p, 'w', encoding='utf-8', newline='').write(x); print('fz ok', f)
