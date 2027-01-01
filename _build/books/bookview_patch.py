# -*- coding: utf-8 -*-
"""قارئ كتب المكتبة (book.html): اختيار شكل القراءة قبل فتح الكتاب (طلب د. إسلام 1 يناير 2027).
صفحة واحدة متصلة (كما كان)، أو صفحتان متقابلتان كالكتاب المطبوع: الكتاب العربي والأردي تبدأ صفحته الأولى من اليمين، وغيرهما من الشمال.
الاختيار لكل كتاب وحده في khadim-book-view، و«تذكّر اختياري» يطبّقه على كل الكتب فلا يُسأل بعدها، وزر «شكل الصفحة» في القائمة يغيّره في أي وقت.
لا يدخل على المصحف (s=ms) ولا على قارئ المتون (matn.html، وهو بالصفحتين أصلًا). الصفحتان تظهران من عرض 700px، وتحته صفحة واحدة.
python3 _build/books/bookview_patch.py <مجلد الموقع>   (من finish.sh). يعيد الكتابة بأمان لو شُغّل أكثر من مرة."""
import sys,re
S=sys.argv[1];p=S+'/book.html';t=open(p,encoding='utf-8',newline='').read()
def sub(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]);t=t.replace(a,b)
if '/*bv*/' not in t:
    # عرض الصفحة: في الصفحتين نصف العرض المتاح
    sub("const W=()=>Math.min(sc.clientWidth-(sc.clientWidth>600?24:0),900)*z;",
        "/*bv*/const BV=window.KHBV||{two:false,rtl:true},TW=()=>!!BV.two&&sc.clientWidth>=700,W=()=>TW()?(Math.min(sc.clientWidth-24,1800)*z-10)/2:Math.min(sc.clientWidth-(sc.clientWidth>600?24:0),900)*z;document.body.classList.toggle('bvl',!BV.rtl);")
    sub("const size=()=>{box.style.width=W()+'px'};",
        "const size=()=>{const t=TW();document.body.classList.toggle('bv2',t);box.style.width=(t?W()*2+10:W())+'px'};")
    # الأسهم ولوحة المفاتيح: صفحتان في كل قلبة
    sub("e.preventDefault();go(cur+1,1)}","e.preventDefault();go(cur+(TW()?2:1),1)}")
    sub("e.preventDefault();go(cur-1,1)}","e.preventDefault();go(cur-(TW()?2:1),1)}")
    # زر «شكل الصفحة» في القائمة
    sub("<button data-m=\"bm\">${iv(J.bm)}${T.bms}</button>",
        "<button data-m=\"bm\">${iv(J.bm)}${T.bms}</button>${M.s==='ms'?'':`<button data-m=\"bv\">${iv('<path d=\"M12 6.500C10 5 7 4.500 3.500 5v13c3.500-.5 6.500 0 8.500 1.500 2-1.500 5-2 8.500-1.500V5C17 4.500 14 5 12 6.500zM12 6.500v13\"/>')}${(window.KHBVT||{}).h||''}</button>`}")
    sub("bm:()=>picks(T.bms,(at().b||[]).map(p=>[1,T.p+' '+p,p]))})[b.dataset.m]()",
        "bm:()=>picks(T.bms,(at().b||[]).map(p=>[1,T.p+' '+p,p])),bv:()=>window.KHBVask&&KHBVask(id,M,1).then(()=>{const p=cur;size();go(p);re()})})[b.dataset.m]()")
    # أزرار القلب على الجانبين في وضع الصفحتين
    sub("let rz=0;addEventListener('resize'",
        "{const nx=document.createElement('div');nx.className='bvn';nx.innerHTML='<button type=\"button\" class=\"bvp\">›</button><button type=\"button\" class=\"bvx\">‹</button>';const K=window.KHBVT||{},[bp,bx]=nx.children,L=BV.rtl!==false;bp.setAttribute('aria-label',K.pv||'');bx.setAttribute('aria-label',K.nx||'');if(!L){bp.textContent='‹';bx.textContent='›';bp.style.cssText='left:10px;right:auto';bx.style.cssText='right:10px;left:auto'}bp.onclick=()=>go(cur-2,1);bx.onclick=()=>go(cur+2,1);document.body.append(nx)}\nlet rz=0;addEventListener('resize'")
    # السؤال قبل فتح الكتاب، والمصحف لا يُسأل
    sub("pdfjsLib.GlobalWorkerOptions.workerSrc='tools/pdf/pdf.worker.min.js';let doc;",
        "if(window.KHBVask&&M.s!=='ms')await KHBVask(id,M);pdfjsLib.GlobalWorkerOptions.workerSrc='tools/pdf/pdf.worker.min.js';let doc;")
JS=r'''<script id="bvjs">/* اختيار شكل القراءة قبل فتح الكتاب (bookview_patch.py) */
(()=>{let LG='ar';try{LG=localStorage.getItem('khadim-lang')||'ar'}catch(e){}const T={ar:{h:'شَكْلُ الصَّفْحَة',q:'كَيْفَ تُحِبُّ أَنْ تَقْرَأَ هَذَا الْكِتَاب؟',o1:'صَفْحَةٌ وَاحِدَةٌ مُتَّصِلَة',d1:'تَنْزِلُ فِي الْكِتَابِ صَفْحَةً بَعْدَ صَفْحَة، كَمَا كَانَ',o2:'صَفْحَتَانِ كَالْكِتَابِ الْمَطْبُوع',d2:'صَفْحَتَانِ مُتَقَابِلَتَان، وَتُقَلِّبُ بِالْأَسْهُم. تَظْهَرَانِ عَلَى الشَّاشَةِ الْعَرِيضَة',rm:'تَذَكَّرِ اخْتِيَارِي لِكُلِّ الْكُتُب',go:'ابْدَأِ الْقِرَاءَة',nt:'وَتُغَيِّرُهُ فِي أَيِّ وَقْتٍ مِنَ «الْقَائِمَة» ← «شَكْلُ الصَّفْحَة».',pv:'الصَّفْحَتَانِ السَّابِقَتَان',nx:'الصَّفْحَتَانِ التَّالِيَتَان'},
en:{h:'Page layout',q:'How would you like to read this book?',o1:'One continuous page',d1:'Scroll through the book page after page, as before',o2:'Two pages like a printed book',d2:'Two facing pages, turned with the arrows. Shown on wide screens',rm:'Remember my choice for all books',go:'Start reading',nt:'You can change it any time from Menu → Page layout.',pv:'Previous two pages',nx:'Next two pages'},
fr:{h:'Mise en page',q:'Comment voulez-vous lire ce livre ?',o1:'Une page continue',d1:'Faites défiler le livre page après page, comme avant',o2:'Deux pages comme un livre imprimé',d2:'Deux pages face à face, tournées avec les flèches. Sur grand écran',rm:'Retenir mon choix pour tous les livres',go:'Commencer la lecture',nt:'Vous pouvez le changer à tout moment depuis Menu → Mise en page.',pv:'Deux pages précédentes',nx:'Deux pages suivantes'},
id:{h:'Tata letak halaman',q:'Bagaimana Anda ingin membaca kitab ini?',o1:'Satu halaman bersambung',d1:'Gulir kitab halaman demi halaman, seperti sebelumnya',o2:'Dua halaman seperti buku cetak',d2:'Dua halaman berhadapan, dibalik dengan panah. Tampil di layar lebar',rm:'Ingat pilihan saya untuk semua kitab',go:'Mulai membaca',nt:'Anda bisa mengubahnya kapan saja dari Menu → Tata letak halaman.',pv:'Dua halaman sebelumnya',nx:'Dua halaman berikutnya'},
ur:{h:'صفحے کی شکل',q:'یہ کتاب آپ کیسے پڑھنا چاہیں گے؟',o1:'ایک مسلسل صفحہ',d1:'کتاب میں صفحہ بہ صفحہ نیچے جائیں، جیسے پہلے تھا',o2:'چھپی کتاب کی طرح دو صفحے',d2:'آمنے سامنے دو صفحے، تیروں سے پلٹیں۔ چوڑی اسکرین پر',rm:'میرا انتخاب تمام کتابوں کے لیے یاد رکھیں',go:'پڑھنا شروع کریں',nt:'آپ اسے کبھی بھی «فہرست» ← «صفحے کی شکل» سے بدل سکتے ہیں۔',pv:'پچھلے دو صفحے',nx:'اگلے دو صفحے'},
ne:{h:'पृष्ठको रूप',q:'यो किताब कसरी पढ्न चाहनुहुन्छ?',o1:'एउटै लगातार पृष्ठ',d1:'पहिलेजस्तै पृष्ठपछि पृष्ठ तल सार्नुहोस्',o2:'छापिएको किताबजस्तै दुई पृष्ठ',d2:'आमनेसामने दुई पृष्ठ, तीरले पल्टाउनुहोस्। चौडा स्क्रिनमा देखिन्छ',rm:'सबै किताबका लागि मेरो रोजाइ सम्झनुहोस्',go:'पढ्न सुरु गर्नुहोस्',nt:'मेनु → पृष्ठको रूपबाट जुनसुकै बेला बदल्न सकिन्छ।',pv:'अघिल्ला दुई पृष्ठ',nx:'अर्का दुई पृष्ठ'}}[LG]||{};
window.KHBVT=T;const K='khadim-book-view',rd=()=>{try{return JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(e){return{}}},wr=v=>{try{localStorage.setItem(K,JSON.stringify(v))}catch(e){}};
// اتجاه الكتاب: العربي والأردي من اليمين، والترجمات بغيرهما (مثل النيبالية) من الشمال
const rtl=M=>!M.nl;
window.KHBVask=(id,M,force)=>{const s=rd(),b=s.b||{},set=v=>{Object.assign(window.KHBV||(window.KHBV={}),{two:v==='two',rtl:rtl(M)})};
 if(!force&&b[id]){set(b[id]);return Promise.resolve()}if(!force&&s.r&&s.d){set(s.d);return Promise.resolve()}
 const cur=b[id]||s.d||'one';set(cur);
 return new Promise(ok=>{const o=document.createElement('div');o.className='bvov';o.innerHTML=`<div class="bvd" role="dialog" aria-modal="true" aria-labelledby="bvq"><h2 id="bvq">${T.q}</h2><div class="bvo"><button type="button" data-v="one" aria-pressed="${cur==='one'}"><i class="bv1"><b></b></i><span><b>${T.o1}</b><small>${T.d1}</small></span></button><button type="button" data-v="two" aria-pressed="${cur==='two'}"><i class="bv2i"><b></b><b></b></i><span><b>${T.o2}</b><small>${T.d2}</small></span></button></div>${force?'':`<label class="bvr"><input type="checkbox"${s.r?' checked':''}> ${T.rm}</label>`}<button type="button" class="bvg">${T.go}</button><p>${T.nt}</p></div>`;
  document.body.append(o);let v=cur;const B=[...o.querySelectorAll('[data-v]')];B.forEach(x=>x.onclick=()=>{v=x.dataset.v;B.forEach(y=>y.setAttribute('aria-pressed',y===x))});
  const done=()=>{const n=rd(),bb=n.b||{};bb[id]=v;n.b=bb;const c=o.querySelector('.bvr input');if(c){n.r=c.checked?1:0;if(c.checked)n.d=v}wr(n);set(v);o.remove();removeEventListener('keydown',kk,true);ok()},kk=e=>{if(e.key==='Escape'||e.key==='Enter'){e.preventDefault();e.stopPropagation();done()}};
  o.querySelector('.bvg').onclick=done;addEventListener('keydown',kk,true);setTimeout(()=>o.querySelector('[aria-pressed="true"]').focus(),30)})}})();
</script>'''
CSS=r'''<style id="bvcss">
/* اختيار شكل القراءة: ورقة من أسفل على الموبايل، وحوار صغير في الوسط على الشاشة العريضة */
.bvov{position:fixed;inset:0;z-index:90;display:flex;align-items:flex-end;justify-content:center;background:#2b232066}
.bvd{box-sizing:border-box;width:100%;max-width:560px;max-height:92vh;overflow:auto;padding:20px 18px calc(18px + env(safe-area-inset-bottom,0px));border-radius:22px 22px 0 0;background:#fffdf6;color:#2b2320;box-shadow:0 -8px 30px #0004;text-align:center}
@media(min-width:700px){.bvov{align-items:center}.bvd{border-radius:22px;padding:22px 22px 18px}}
.bvd h2{margin:0 0 12px;font-size:21px;line-height:1.5;color:#6a2a33}
.bvo{display:grid;gap:10px}
.bvo button{display:flex;align-items:center;gap:14px;padding:12px 14px;border:1.5px solid #d3b272;border-radius:16px;background:#fffaf0;color:inherit;font:inherit;text-align:start;cursor:pointer}
.bvo button[aria-pressed=true]{border-color:#6a2a33;background:#f6ead0;box-shadow:inset 0 0 0 1.5px #6a2a33}
.bvo span{display:grid;gap:2px}.bvo span b{font-size:18px;color:#6a2a33}.bvo small{font-size:14.5px;line-height:1.5;color:#6b5d50}
.bvo i{flex:none;display:flex;gap:3px;align-items:center;justify-content:center;width:52px;height:44px;border-radius:9px;background:#efe4cc}
.bvo i b{display:block;width:18px;height:30px;border:1.5px solid #8a6420;border-radius:2px;background:#fff}
.bvr{display:flex;align-items:center;justify-content:center;gap:8px;margin:14px 0 4px;font-size:15.5px;cursor:pointer}.bvr input{width:20px;height:20px;accent-color:#6a2a33}
.bvg{display:block;width:100%;min-height:48px;margin:10px 0 6px;border:0;border-radius:14px;background:#6a2a33;color:#fdf1d3;font:700 18px/1.4 "SheikhText","Amiri",system-ui,sans-serif;cursor:pointer}
.bvd p{margin:4px 0 0;font-size:13.5px;color:#7a6b5c}
body[data-pp=n] .bvd{background:#1d1b19;color:#eee}body[data-pp=n] .bvo button{background:#262320}body[data-pp=n] .bvo button[aria-pressed=true]{background:#3a2f22}
/* الصفحتان: شبكة من عمودين، والعربي يبدأ من اليمين */
body.bv2 #in{display:grid;grid-template-columns:1fr 1fr;column-gap:10px;direction:rtl;align-items:start}
body.bv2.bvl #in{direction:ltr}
body.bv2 #in>.it{grid-column:1/-1}
body.bv2 .pp{margin:0 0 12px}
.bvn{display:none}
body.bv2 .bvn{display:block}
.bvn button{position:fixed;z-index:57;top:50%;transform:translateY(-50%);width:46px;height:64px;border:1.5px solid #d3b272;border-radius:14px;background:#fffdf6e6;color:#6a2a33;font:700 30px/1 system-ui;box-shadow:0 5px 12px -5px #0008;cursor:pointer}
.bvn .bvp{right:10px}.bvn .bvx{left:10px}
body:has(.ik-dk:not(.off)) .bvn{display:none}
</style>'''
t=re.sub(r'<style id="bvcss">.*?</style>','',t,flags=re.S);t=re.sub(r'<script id="bvjs">.*?</script>','',t,flags=re.S)
# قبل سكربت القارئ الرئيسي (بعد ink.js)، لتكون الدالة جاهزة عند فتح الكتاب
assert t.count('<script src="tools/ink.js')==1
i=t.index('<script src="tools/ink.js');t=t[:i]+CSS+JS+t[i:]
open(p,'w',encoding='utf-8',newline='').write(t)
print('bookview ok')
