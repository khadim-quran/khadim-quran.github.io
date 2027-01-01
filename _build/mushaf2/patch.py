# -*- coding: utf-8 -*-
"""المصحف الهادئ (26 ديسمبر 2026؛ 27 ديسمبر: رمز الصفحة على الإطار في المنتصف، والرأس بنصف الجزء): سطر علوي واحد، وخمسة أزرار أسفل، و«المزيد»، ووسام الربع في الهامش، ورأس صفحة واضح، والألوان من أول دخول.
python3 _build/mushaf2/patch.py <مجلد الموقع>   (آمن لو اتكرر. يشغّله finish.sh بعد flip وقبل adult_build). مصحف الأطفال (?kd=) لا يتغير."""
import sys,os,re
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));rd=lambda f:open(D+'/'+f,encoding='utf-8').read().strip()
HD='<!--m20--><style>'+rd('m2.css')+'</style><!--/m20-->'
# هندسة الصفحة على الموبايل: إطار أنحف وهامش خارجي (gu) لوسام الربع، ورأس (hs)
GEO='''/*m2g0*//[?&]kd=/.test(location.search)||document.documentElement.classList.add('m2');window.KM2=()=>document.documentElement.classList.contains('m2')&&!wide&&(dim.w<560||!!(window.LKH&&LKH()));
window.FXm=()=>{const c=document.body.classList;return document.documentElement.classList.contains('m2')&&innerWidth<560&&!c.contains('smc')&&!c.contains('trm')&&!c.contains('smcpre')};
window.KMsl=(b,d)=>{const y=!!d[b.dataset.rb],x=b.querySelector('.dk');b.classList.toggle('dn',y);if(y&&!x)b.insertAdjacentHTML('beforeend','<i class="dk">✓</i>');if(!y&&x)x.remove()};
window.KMdn=i=>LS.g('rubd',{})[i]?' ✓':'';
window.KMsj=(()=>{let M=null;return p=>{if(!M){M={};const T=typeof RIW==='undefined'?new Set('7:206 13:15 16:50 17:109 19:58 22:18 22:77 25:60 27:26 32:15 38:24 41:38 53:62 84:21 96:19'.split(' ')):null,E={};for(const q of PN)for(const l of D.pages[q])if(Array.isArray(l))for(const w of l){const a=w[1]+':'+w[2];if(T?T.has(a)&&w[3]:JSON.stringify([w[0],w[4]]).includes('۩'))E[a]=[q,w[3]]}for(const a in E)(M[E[a][0]]=M[E[a][0]]||[]).push(a+':'+E[a][1])}return M[p]||[]}})();
window.KM2d=(slot,p,o)=>{const pg=slot.querySelector('.page'),ln=slot.querySelector('.lines');if(!pg||!ln)return;const c=pg.querySelectorAll(':scope>.ct'),bk=pg.querySelector('.bk'),rt=p%2,r=rubOf(...firstStart(p)),h=document.createElement('div');h.className='m2h';h.style.height=o.hd+o.hs+'px';
 h.innerHTML=`<span>الْجُزْء ${A0(Math.floor(r/8)+1)} · ${Math.floor(r/4)%2?'النِّصْفُ الثَّانِي':'النِّصْفُ الْأَوَّل'}<i class="m2q">${[0,1,2,3].map(i=>`<i${i<=r%4?' class="o"':''}></i>`).join('')}</i></span><span>سُورَة ${esc(D.names[first(p)[0]-1].replace(/[\\u064b-\\u0652\\u06e1]/g,''))}</span>`;c[0].remove();c[1].remove();pg.prepend(h);
 if(o.jw)ln.querySelectorAll('.ln').forEach(l=>{if(!l.querySelector('.wd'))return;let w=0;for(const e of l.children)w+=e.offsetWidth;if(w>ln.offsetWidth*.86&&w<=ln.offsetWidth)l.classList.add('j')});
 const n=c[2];n.classList.add('m2n');n.style.top=o.pageH-2*o.bt+(o.bt>6?o.bt*.5:-9)+'px';
 const L=ln.getBoundingClientRect(),z=L.width/(ln.offsetWidth||1)||1;
 if(p>2)D.rub.forEach((x,i)=>{if(x[3]!==p||!i)return;const e=ln.querySelector(`[data-k="${x[0]}:${x[1]}:1"]`);if(!e)return;const l=e.closest('.ln').getBoundingClientRect(),w=e.getBoundingClientRect(),H=l.height/z,T=(l.top-L.top)/z,b=document.createElement('div'),d=document.createElement('div');b.dataset.rb=i;b.tabIndex=0;b.setAttribute('role','button');
  d.className='m2w';d.style.cssText=`top:${T+H*.06}px;height:${H*.88}px;width:${Math.min(ln.offsetWidth,(w.right-L.left)/z+4)}px`;ln.prepend(d);
  b.className='m2b'+(i%4?'':' h');b.innerHTML=(i%8?'':`<span>الْجُزْء ${A0(i/8+1)}</span>`)+`<span>${['','رُبْع ','نِصْف ','ثَلَاثَةُ أَرْبَاع '][i%4]}الْحِزْب</span><b>${A0(Math.floor(i/4)+1)}</b>`;b.style.cssText=`${rt?'right':'left'}:${o.bw>6?-o.bw-3:-o.bw}px;width:${o.bw>6?o.bw+o.gu+6:o.gu+4}px`;b.insertAdjacentHTML('beforeend','<i class="hz"></i>');KMsl(b,LS.g('rubd',{}));pg.append(b);const hh=b.offsetHeight/2+8;b.style.top=Math.max(o.hd+o.hs+hh,Math.min(o.pageH-2*o.bt-hh-6,T+H/2+o.hd+o.hs))+'px'});
 // وسام السجدة عند سطرها، ولا يتراكب مع وسام الربع
 KMsj(p).forEach(k=>{const e=ln.querySelector(`[data-k="${k}"]`);if(!e)return;const l=e.closest('.ln').getBoundingClientRect(),b=document.createElement('div');b.className='m2b sj';b.dataset.sj=k;b.tabIndex=0;b.setAttribute('role','button');b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 21V11.500C5 7 9 5.500 12 3c3 2.500 7 4 7 8.500V21M3.500 21h17M9.500 21v-7a2.500 2.500 0 0 1 5 0v7"/></svg><span>سَجْدَة</span>';b.style.cssText=`${rt?'right':'left'}:${o.bw>6?-o.bw-3:-o.bw}px;width:${o.bw>6?o.bw+o.gu+6:o.gu+4}px`;pg.append(b);
  const h=b.offsetHeight/2+7,lo=o.hd+o.hs+h,hi=o.pageH-2*o.bt-h-6;let y=Math.max(lo,Math.min(hi,(l.top+l.height/2-L.top)/z+o.hd+o.hs));
  pg.querySelectorAll('.m2b[data-rb]').forEach(m=>{const my=parseFloat(m.style.top),n=h+m.offsetHeight/2+9;if(Math.abs(y-my)<n)y=y<=my&&my-n>=lo||my+n>hi?my-n:my+n});b.style.top=y+'px'})};/*m2g1*/
'''
def geo(t,f):
    t=re.sub(r'/\*m2g0\*/.*?/\*m2g1\*/\n','',t,flags=re.S)
    i=t.index('async function render(p){');j=t.index('deco(slot);if(p===cur',i)
    r=t[i:j]
    if 'G2=' not in r:
        def s(a,b,n=1):
            nonlocal r
            assert r.count(a)==n,(f,r.count(a),a);r=r.replace(a,b)
        s('k=dim.w<560?.72:.9,Z=window.frameOf?frameOf():ST[paper],','G2=window.KM2&&KM2()?1:0,k=dim.w<560?G2?.5:.72:.9,Z0=window.frameOf?frameOf():ST[paper],Z=G2?{...Z0,o:0}:Z0,gu=G2?Z0.W===1000?24:14:0,hs=G2?22:0,fo=G2?window.LKH&&LKH()&&!LKH().f?19:7:0,')
        s('f=(w-2*b-2*x)/em','f=(w-2*b-2*x-2*gu)/(em*(G2&&!few?%s:1))'%('1.05' if f.startswith('mushaf') else '1'))
        s('few?2.6:%s)'%('2.3' if f.startswith('mushaf') else '1.95'),'few?2.6:G2?2.65:%s)'%('2.3' if f.startswith('mushaf') else '1.95'))
        s('+2*m.b*TB+2*m.v','+2*m.b*TB+2*m.v+hs+fo')
        s('-2*bt-2*hd)/n','-2*bt-2*hd-hs-fo)/n')
        s('+2*bt+2*hd;','+2*bt+2*hd+hs+fo;')
        s('padding:${hd}px ${px}px"','padding:${hd+hs}px ${px+gu}px ${hd+fo}px ${px+gu}px"')
        r=re.sub(r"const rs=(RIW==='shubah'&&)?!few&&bw>27",lambda m:'const rs=!G2&&'+(m[1] or '')+'!few&&bw>27',r);assert '!G2&&' in r
        s('inkDraw(p);','G2&&KM2d(slot,p,{bw,bt,hd,hs,gu,pageH,jw:%d&&!few});inkDraw(p);'%(f.startswith('mushaf')))
    # حجم خط المصحف وحده (1 يناير 2027): أصغر = الصفحة كلها أصغر، وأكبر = يأخذ الخط من عرض الإطار والهامش حتى لا يبقى منهما شيء، والسطور كما هي
    if 'MZ=' not in r:
        def s2(a,b):
            nonlocal r
            assert r.count(a)==1,(f,r.count(a),a);r=r.replace(a,b)
        s2('G2=window.KM2&&KM2()?1:0,','G2=window.KM2&&KM2()?1:0,MZ=window.KMz?KMz():1,')
        r,n=re.subn(r"const calc=w=>\{const b=BW\(w\),x=w\*\.012,f=\(w-2\*b-2\*x-2\*gu\)/\(em\*\(G2&&!few\?([\d.]+):1\)\);return\{b,x,f,v:f\*\.22\}\};",
            lambda m:"const calc=w=>{let b=BW(w),x=w*.012,g=gu;const E=em*(G2&&!few?%s:1);let f=(w-2*b-2*x-2*g)/E;if(MZ>1){const F=2*b+2*x+2*g,z=Math.min(MZ*f,(w-4)/E),s=F?Math.max(0,Math.min(1,(w-z*E)/F)):0;b*=s;x*=s;g*=s;f=z}return{b,x,f,v:f*.22,g}};"%m[1],r);assert n==1,(f,'calc')
        s2('let lo=60,hi=dim.w,M=calc(hi);','let lo=60,hi=dim.w*Math.min(1,MZ),M=calc(hi);')
        s2('}M=calc(lo)}else lo=dim.w;','}M=calc(lo)}else lo=hi;')
        s2('padding:${hd+hs}px ${px+gu}px ${hd+fo}px ${px+gu}px"','padding:${hd+hs}px ${px+M.g}px ${hd+fo}px ${px+M.g}px"')
        s2('G2&&KM2d(slot,p,{bw,bt,hd,hs,gu,pageH','G2&&KM2d(slot,p,{bw,bt,hd,hs,gu:M.g,pageH')
    t=t[:i]+GEO+r+t[j:]
    # الصفحة ثابتة المقاس على الموبايل: الشريطان يطفوان فوقها فلا تنضغط السطور ولا تقفز الصفحة
    def z(a,b,n=1):
        nonlocal t
        if b in t: return
        assert t.count(a)==n,(f,t.count(a),a);t=t.replace(a,b)
    z("(B.contains('ui')&&!land&&!edit?$('bt')","(B.contains('ui')&&!land&&!edit&&!FXm()?$('bt')")
    z("!edit&&B.contains('ui')&&!land?$('bb')","!edit&&B.contains('ui')&&!land&&!FXm()?$('bb')")
    z("&&!FXm()?$('bb').offsetHeight:0)","&&!FXm()?$('bb').offsetHeight+(window.KM2&&document.documentElement.classList.contains('m2')&&!B.contains('smc')?20:0):0)")
    z("function setV(n,auto){B.classList","function setV(n,auto){const n0=B.classList.contains('nofr');B.classList")
    z("layout();arm()}","if(!FXm()||n0!==(n===2))layout();arm()}")
    z("${khTurn.ui(sw)}","${khTurn.ui(sw)}${window.KMrb?KMrb.ui():''}");z("khTurn.wire();","khTurn.wire();window.KMrb&&KMrb.wire();")
    z("+row(r[3],AR(i%8+1),","+row(r[3],AR(i%8+1)+(window.KMdn?KMdn(i):''),")
    z("drawing()||e.target.closest('button'))return","drawing()||e.target.closest('button,.m2b,.rb[data-rb]'))return")
    z('<div class="rb" style=','<div class="rb" data-rb="${i}" style=')
    if f.startswith('mushaf'):
        z("${n>1?Math.round(i*100/(n-1)):0}% 96%/${100/n}% 3px no-repeat","${n>1?Math.round(i*100/(n-1)):0}% var(--ky,96%)/${100/n}% var(--ku,3px) no-repeat")
        z("color-mix(in srgb,var(--${top}) 21%,transparent),color-mix(in srgb,var(--${top}) 21%,transparent)) 0 78%/100% 82% no-repeat","color-mix(in srgb,var(--${top}) var(--km,21%),transparent),color-mix(in srgb,var(--${top}) var(--km,21%),transparent)) 0 70%/100% var(--kh,82%) no-repeat")
    return t
for b in('mushaf','riwayat'):
    for l in('','-en','-ur'):
        f=f'{b}{l}.html';p=f'{S}/{f}';t=open(p,encoding='utf-8',newline='').read()
        t=re.sub(r'<!--m2(\d)-->.*?<!--/m2\1-->','',t,flags=re.S);t=geo(t,f)
        t=re.sub(r'/\*m2j0\*/.*?/\*m2j1\*/\n','',t,flags=re.S);assert t.count('/*bar1*/\n')==1
        t=t.replace('/*bar1*/\n','/*bar1*/\n/*m2j0*/'+rd('m2.js')+'\n'+rd('rub.js')+'/*m2j1*/\n')
        k=t.rindex('</body>');q=t.rfind('<!--kq1-->');k=q if q>0 else k
        t=t[:k]+HD+t[k:]
        open(p,'w',encoding='utf-8',newline='').write(t);print('m2 ok',f)
# البرنامج: المصحف المصغّر يرجعك إلى صفحتك بضغطة، والترس والدليل على سطر واحد
MB="""function p1Back(){let f=null;try{f=JSON.parse(localStorage.getItem('khadim-from-mushaf')||'null')}catch(e){}/*m2*/
 const old=document.querySelector('.msback');if(!f||Date.now()-f.t>12*3600e3||!/^(mushaf|riwayat)(-\\w\\w)?(\\.html)?$/.test(f.f||'')||f.u&&!f.u.startsWith(f.f)){if(old)old.remove();return}if(old)return;
 const b=document.createElement('div');b.className='msback mini';b.innerHTML=`<a><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="M12 6.500C10 4.800 7 4.300 3.500 4.500v13.500c3.500-.2 6.500.3 8.500 2 2-1.700 5-2.200 8.500-2V4.500C17 4.300 14 4.800 12 6.500zM12 6.500V20"/></svg></i><span><b></b><small>${T.msBack}</small></span></a><button type="button" aria-label="${T.msClose}">×</button>`;
 const a=b.querySelector('a');a.href=f.u||f.f;a.querySelector('b').textContent=[f.s,T.msPage+' '+AR(f.p),f.r].filter(Boolean).join(' · ');
 const clr=()=>{try{localStorage.removeItem('khadim-from-mushaf')}catch(e){}b.remove()};b.querySelector('button').onclick=clr;document.body.appendChild(b);document.body.classList.add('hasmini')}
addEventListener('pageshow',e=>{if(e.persisted)p1Back()});
"""
IC="""<style id="m2app">@font-face{font-family:KhUI;src:url(fonts/noto-naskh-400.woff2);font-display:swap}
html body .msback.mini{inset-inline:12px;max-width:430px;margin:auto;border-radius:18px;background:linear-gradient(170deg,#7a303b,#501d27);border:1.5px solid #d3b272}html body .msback.mini a{flex:1;min-width:0;gap:11px;padding:8px 12px;font-family:KhUI,system-ui,sans-serif;font-weight:400}html body .msback.mini i{flex:none;display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:#f8e7bb;color:#6a2a33}html body .msback.mini i svg{width:26px;height:26px}html body .msback.mini span{display:grid;min-width:0;gap:3px}html body .msback.mini b{font-size:16px;line-height:1.4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}html body .msback.mini small{font-size:13.5px;line-height:1.3;color:#ecd6b4}html body .msback.mini button{width:48px;min-height:48px;font-size:24px}body.hasmini #app{padding-bottom:84px!important}
html body #app .top:has(>.gear){padding-inline-end:0!important}html body #app .top>.gear:not(.gdq){position:static!important;order:6;flex:none;width:44px!important;height:44px!important;margin:0!important}html body #app .top>.gdq{order:5!important;display:inline-flex!important;align-items:center;gap:6px;width:auto!important;height:44px!important;min-height:0!important;padding:0 13px!important;margin:0!important;margin-inline-start:auto!important;box-sizing:border-box}html body #app .top>.gdq svg{width:20px;height:20px}html body #app .top>.gdq::after{content:"__G__";font:400 15.5px/1 KhUI,system-ui,sans-serif}html[lang=ur] body #app .top>.gdq::after{font-family:inherit}html[lang=id] body #app .top>.gdq::after{content:"Panduan"}</style>"""
for f,w in(('index.html','الدَّلِيل'),('en.html','Guide'),('ur.html','رہنما')):
    p=S+'/'+f;t=open(p,encoding='utf-8',newline='').read();t=re.sub(r'<style id="m2app">.*?</style>','',t,flags=re.S)
    i=t.index('function p1Back(){');j=t.index('new MutationObserver(p1Tidy)',i);t=t[:i]+MB+t[j:]
    k=t.rindex('</body>');t=t[:k]+IC.replace('__G__',w)+t[k:];open(p,'w',encoding='utf-8',newline='').write(t);print('mini ok',f)
# لكل رواية أرباعها المحفوظة: المفتاح يحمل اسم الرواية
import glob
for p in sorted(glob.glob(S+'/riwayat*.html')):
    t=open(p,encoding='utf-8',newline='').read()
    if '|rubd|' not in t:
        assert t.count('^(page|trk|ink|')==1,p;t=t.replace('^(page|trk|ink|','^(page|trk|rubd|ink|');open(p,'w',encoding='utf-8',newline='').write(t);print('riwaya rubd ok',os.path.basename(p))
# الأرباع المحفوظة تنتقل مع حساب القارئ، ونسخة أقدم لا تعرفها لا تُعد حذفًا
import glob
for p in sorted(glob.glob(S+'/*.html')):
    t=open(p,encoding='utf-8',newline='').read();o=t
    t=t.replace("MK=xr(['hl','ul','mine','notes'])","MK=xr(['hl','ul','mine','notes','rubd'])").replace("k.includes('~')?b.ms[k]:undefined","k.includes('~')||k==='rubd'?b.ms[k]:undefined")
    if t!=o:open(p,'w',encoding='utf-8',newline='').write(t);print('sync ok',os.path.basename(p))
