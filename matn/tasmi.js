// مولَّد من tasmi/tasmi.js بـ _build/matn/mushaf_build.py: لا يُعدَّل بيد
// تسميع المتن بالصوت: يخفي الآيات، ويتابع القارئ كلمة كلمة على الجهاز نفسه، وينبّه عند الخطأ. الصوت لا يُسجَّل ولا يُرسل.
(()=>{const LN=document.documentElement.lang,q=i=>document.getElementById(i);if(!q('bb')||!q('b-au'))return;
const L={
ar:{du:"لَمْ تُسْمَعْ بِوُضُوح، رَاجِعْهَا",vw:'اعْرِضْه',da:'مَسْحُ الْكُلّ',dq:'اضْغَطْ مَرَّةً أُخْرَى لِلْمَسْح',dx:'حَذْفُ هَذَا الْخَطَأ',ds:'حَذْفُ هَذِهِ الْجَلْسَة',wh:'تُحْفَظُ عَلَى جِهَازِك، وَفِي حِسَابِكَ أَنْتَ عَلَى Google Drive إِذَا سَجَّلْتَ الدُّخُول. وَلَا يُحْفَظُ مِنْهَا شَيْءٌ عِنْدَنَا.',mx:'أَخْطَائِي',bk2:'رُجُوع',of:'مِن',se:'جَلَسَاتِي وَأَخْطَائِي',nse:'لَمْ تُسَجَّلْ جَلَسَاتٌ بَعْد',fq:'أَنْهَيْتَ الْجَلْسَة؟',fd:'تَمّ، اعْرِضْ أَخْطَائِي',fc:'أَكْمِلِ التَّسْمِيع',smk:'أَظْهِرْ أَخْطَائِي عَلَى صَفَحَاتِ الْمَتْن',sn2:'دِقَّةُ التَّنْبِيه',sk2:['دَقِيقَة: وَتُلَوِّنُ الْمَشْكُوكَ فِيهِ بِالْبُرْتُقَالِيّ','مُتَوَازِنَة: الُوَاضِحُ فَقَط'],wt:'الْمَوْضِعُ الَّذِي انْتَقَلْتَ إِلَيْه',hw:'لُقِّنْتَ كَلِمَة',pl2:'الْمَوَاضِع',ia:'التَّسْمِيعُ لَا يَعْمَلُ دَاخِلَ مُتَصَفِّحِ التَّطْبِيقَات، مِثْلِ فِيسْبُوك وَإِنْسْتَجْرَام وَتِيلِجْرَام، لِأَنَّهُ لَا يَسْمَحُ بِالْمِيكْرُوفُون. انْسَخِ الرَّابِط، وَافْتَحْهُ فِي كْرُوم أَوْ سَفَارِي.',cp:'انْسَخِ الرَّابِط',cpd:'نُسِخَ الرَّابِط',ob:'هَذَا الْمُتَصَفِّحُ لَا يَدْعَمُ التَّسْمِيعَ بِالصَّوْت. حَدِّثْهُ، أَوِ افْتَحِ الْمَوْقِعَ فِي كْرُوم عَلَى أَنْدْرُويد، أَوْ سَفَارِي عَلَى آيْفُون بِنِظَامِ 16.4 أَوْ أَحْدَث.',mb:'الْمِيكْرُوفُونُ مَشْغُولٌ بِتَطْبِيقٍ آخَر، مِثْلِ مُكَالَمَةٍ أَوْ تَسْجِيل. أَغْلِقْهُ ثُمَّ أَعِدِ الْمُحَاوَلَة.',dv:'لَمْ يَسْتَطِعْ هَذَا الْجِهَازُ تَشْغِيلَ التَّسْمِيع. أَغْلِقِ التَّطْبِيقَاتِ الْأُخْرَى ثُمَّ أَعِدِ الْمُحَاوَلَة، أَوْ جَرِّبْهُ فِي كْرُوم.',spc:'الْمِسَاحَةُ عَلَى الْجِهَازِ لَا تَكْفِي، وَالتَّسْمِيعُ يَحْتَاجُ نَحْوَ 60 مِيجَابَايْت. فَرِّغْ مِسَاحَةً ثُمَّ أَعِدِ الْمُحَاوَلَة.',rc:'رَمْز',tb:'لَمْسَةٌ عَلَى الصَّفْحَةِ تُخْفِي الشَّرِيطَ، وَلَمْسَةٌ أُخْرَى تُظْهِرُه',rq:'سَمِّعْ أَخْطَائِي',rqt:'تُسَمِّعُ الْآيَاتِ الَّتِي أَخْطَأْتَ فِيهَا وَحْدَهَا، آيَةً بَعْدَ آيَة',rqa:'آيَاتُ أَخْطَائِي',gs:"ضَبْط",sg:"ضَبْطُ التَّسْمِيع",go2:"اقْرَأْ مِنْ أَيِّ بَيْت، وَسَأَفْتَحُهُ لَك",sn:"صَوْتُ التَّنْبِيه",sk:["تَنْبِيهٌ بَسِيط", "تِيت تِيت", "طَرْقُ الْبَاب", "عُصْفُور", "قَطْرَةُ مَاء", "اهْتِزَازٌ فَقَط", "بِلَا صَوْت"],vl:"دَرَجَةُ الصَّوْت",vk:["هَادِئ", "مُتَوَسِّط", "عَالٍ"],vb:"اهْتِزَازٌ مَعَ الصَّوْت",ni:"الِاهْتِزَازُ غَيْرُ مُتَاحٍ عَلَى هَذَا الْجِهَاز",pl:"مَكَانُ الزِّرّ",pr:["يَمِين", "يَسَار"],mv:"انْتَقَلْتَ إِلَى",sv:"أَنْهَيْتُ التَّسْمِيع",ok:"تَمّ",O:["اسْتِمَاع", "الْوَضْعُ الْآن: ", "اضْغَطْ مُطَوَّلًا لِتَخْتَار", "تُقْرَأُ لَكَ الْآيَاتُ بِصَوْتِ الْقَارِئ", "تَقْرَأُ أَنْتَ مِنْ حِفْظِك، وَنُنَبِّهُكَ عِنْدَ الْخَطَأ", "إِيقَاف", "تَشْغِيل"],t:'تَسْمِيع',h:'التَّسْمِيعُ مِنْ حِفْظِك',hd:'أَخْفِ الْأَبْيَات، وَتَظْهَرُ كُلُّ كَلِمَةٍ عِنْدَمَا أَقْرَؤُهَا',bp:'صَوْتٌ عِنْدَ الْخَطَأ',mk:'عَلِّمْ أَخْطَائِي عَلَى صَفَحَاتِ الْمَتْن',go:'ابْدَأِ التَّسْمِيع',one:'أَوَّلَ مَرَّةٍ فَقَط: يُحَمَّلُ مِلَفُّ التَّعَرُّفِ عَلَى الْقِرَاءَة، وَهُوَ نَفْسُهُ مِلَفُّ الْمُصْحَف (حَوَالَيْ 56 مِيجَابَايْت)، وَيُفَضَّلُ الُوَاي فَاي. بَعْدَهَا يَعْمَلُ بِدُونِ إِنْتَرْنِت.',nt:'صَوْتُكَ يُعَالَجُ عَلَى جِهَازِك، وَلَا يُسَجَّلُ وَلَا يُرْسَل. التَّسْمِيعُ يُتَابِعُ الْحِفْظ، وَلَا يُغْنِي عَنِ الْقِرَاءَةِ عَلَى شَيْخ. مِيزَةٌ تَجْرِيبِيَّة: قَدْ تُخْطِئُ مَعَ الْقِرَاءَةِ السَّرِيعَةِ جِدًّا أَوِ الْإِنْشَادِ الْمَمْدُودِ أَوِ الضَّوْضَاء.',rs:'أَكْمِلْ مِنْ حَيْثُ وَقَفْت',ls:'آخِرُ مَا سَمَّعْت',ld:'جَارٍ التَّحْضِير',ld2:'جَارٍ تَشْغِيلُ الْمُتَابَعَة…',ca:'إِلْغَاء',li:'ابْدَأِ الْقِرَاءَة، أَنَا أَسْمَعُك',er:['بَدَّلْتَهَا','نَسِيتَهَا','زِيَادَةٌ قَبْلَهَا','أَبْيَاتٌ مَتْرُوكَة'],al:['كَلِمَةٌ مُخْتَلِفَة','كَلِمَةٌ مَتْرُوكَة','كَلِمَةٌ زَائِدَة','تَرَكْتَ جُزْءًا'],w:'كَلِمَة',a:'بَيْت',sh:'إِظْهَار',hi:'إِخْفَاء',en:'إِنْهَاء',st:'رَاجِعْ هَذَا الْمَوْضِع، أَوِ اطْلُبْ كَلِمَة',dn:'مَا شَاءَ الله، أَتْمَمْتَ التَّسْمِيع',pt:'انْتَهَى التَّسْمِيع',mn:'أَخْطَاء',hn:'مُسَاعَدَات',ac:'أَبْيَات',no:'بِلَا أَخْطَاء، بَارَكَ اللهُ فِيك',nx:'أَكْمِلْ مَا بَعْدَهَا',ag:'أَعِدِ التَّسْمِيع',tm:'اضْغَطْ عَلَى الْمَوْضِعِ لِتَرَاهُ فِي صَفْحَتِه',md:'عُلِّمَتْ عَلَى الصَّفْحَةِ بِاللَّوْنِ الْأَحْمَر، وَتُزَالُ مِنْ أَدَاةِ «خَطَأ» فِي الْقَلَم',ed:'الْمِيكْرُوفُونُ غَيْرُ مَسْمُوحٍ بِه. اسْمَحْ بِهِ لِلْمَوْقِعِ مِنْ إِعْدَادَاتِ الْمُتَصَفِّح، ثُمَّ أَعِدِ الْمُحَاوَلَة.',en2:'لَمْ نَجِدْ مِيكْرُوفُونًا مُتَاحًا.',el:'لَمْ يَكْتَمِلِ التَّحْمِيل. تَأَكَّدْ مِنَ الْإِنْتَرْنِت وَالْمِسَاحَة، ثُمَّ أَعِدِ الْمُحَاوَلَة.',ex:'تَوَقَّفَ التَّسْمِيع. أَعِدِ الْمُحَاوَلَة.',sc:'خ'},
},T=L.ar;
const BASE=new URL('tasmi/',location.href).href,ico=d=>`<svg viewBox="0 0 24 24"><path d="${d}"/></svg>`,MIC='M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM5.500 11a6.500 6.500 0 0 0 13 0M12 17.500V21M8.500 21h7';
const V=()=>LS.g('smcm',{}),SV=v=>LS.s('smcm',v),HG=()=>LS.g('smch',{}),HS=o=>LS.s('smch',o),HL=()=>Object.values(HG()).sort((a,b)=>b.t-a.t);{const v=V();if(v.h){const o=HG();v.h.forEach(x=>o[x.t]=o[x.t]||x);HS(o);delete v.h;SV(v)}}const nm=(s,a)=>'الْبَيْت '+AR(a),rng=(x,y)=>x[1]===y[1]?nm(...x):'الْأَبْيَات '+AR(x[1])+' – '+AR(y[1]);
// كلمات المصحف بالترتيب، وترقيم المحرك يزيد كلمة في أربعة مواضع كُتبت فيها كلمتان معًا في صفحات المصحف
const WL=[],WI={},WG={};PN.forEach(p=>D.pages[p].forEach(l=>Array.isArray(l)&&l.forEach(w=>{if(!w[0])return;const k=w[1]+':'+w[2]+':'+w[3];if(k in WI)return;WI[k]=WL.length;WL.push([w[1],w[2],w[3],p,w[5]||p]);WG[k]=[w[0],p]})));
const SPL={'2:181':3,'8:6':4,'13:37':8,'37:130':3},ix=w=>{const j=SPL[w.surah+':'+w.ayah];return WI[w.surah+':'+w.ayah+':'+(j&&w.word>j?w.word-1:w.word)]};
const ax=(s,a)=>WI[s+':'+a+':1'],lastOf=(s,a)=>{let i=ax(s,a);while(WL[i+1]&&WL[i+1][0]===s&&WL[i+1][1]===a)i++;return i};
const SPK='M4 9v6h4l5 4V5L8 9zM16.500 8.500a5 5 0 0 1 0 7M19 6a8.500 8.500 0 0 1 0 12';
// الزر الكبير: ضغطة تبدأ الوضع الحالي، والدائرة الصغيرة تقلبه، والضغط المطوّل يعرض الوضعين
const orb=document.createElement('div');orb.id='smco';orb.innerHTML=`<button type="button" id="smcom"><i class="hal"></i><span class="fc fa">${ico(MIC)}<b>${T.t}</b></span><span class="fc fb">${ico(SPK)}<b>${T.O[0]}</b></span><span class="fc fx"><svg viewBox="0 0 24 24"><path d="M7 7h10v10H7z"/></svg><b></b></span></button><button type="button" id="smcof"></button>`;q('bb').append(orb);
let X=null,E=null,eng=null,ab=null;let md='t',lpT=0,held=false;const pop=document.createElement('div');pop.id='smcop';pop.hidden=true;pop.setAttribute('role','menu');document.body.append(pop);
const mode=(m,s)=>{md=m;if(s){const v=V();(v.o=v.o||{}).md=m;SV(v)}const l=Q.length&&m==='l',f=X?3:l?4:0;orb.dataset.m=m;orb.dataset.f=f;const w=X?T.en:l?(A.paused?T.O[6]:T.O[5]):'';orb.querySelector('.fx b').textContent=w;orb.querySelector('.fx path').setAttribute('d',X?'M7 7h10v10H7z':A.paused?'M8 5l11 7-11 7z':'M8 5v14M16 5v14');
 q('smcom').setAttribute('aria-label',w||(m==='t'?T.t:T.O[0]));q('smcof').innerHTML=ico(m==='t'?SPK:MIC);q('smcof').setAttribute('aria-label',m==='t'?T.O[0]:T.t)};
const shutP=()=>{pop.hidden=true};
function openT(){q('to').style.display='none';shut();if(Q.length)stop();begin()}
const fire=()=>{if(X)return finish();return khMatn.ask();if(Q.length)return tog();q('b-au').click()};
const menuP=()=>{pop.innerHTML=[['t',MIC,T.t,T.O[4]]].map(x=>`<button role="menuitem" data-md="${x[0]}" aria-pressed="${x[0]===md}">${ico(x[1])}<span><b>${x[2]}</b><small>${x[3]}</small></span></button>`).join('')+`<button role="menuitem" data-hs="1">${ico('M8 6h12M8 12h12M8 18h12M4 6h.01M4 12h.01M4 18h.01')}<span><b>${T.se}</b></span></button><button role="menuitem" data-st="1">${ico('M4 7h10M18 7h2M4 17h2M10 17h10M14 7a2 2 0 1 0 4 0 2 2 0 1 0-4 0zM6 17a2 2 0 1 0 4 0 2 2 0 1 0-4 0z')}<span><b>${T.sg}</b></span></button>`;pop.querySelector('[data-st]').onclick=()=>{shutP();sheet()};pop.querySelector('[data-hs]').onclick=()=>{shutP();hist()};const R=orb.getBoundingClientRect();pop.style.bottom=innerHeight-R.top+12+'px';pop.hidden=false;pop.querySelectorAll('[data-md]').forEach(b=>b.onclick=()=>{shutP();mode(b.dataset.md,1);if(md==='t'||!Q.length)fire()})};
q('smcom').onpointerdown=()=>{held=false;clearTimeout(lpT);if(!X)lpT=setTimeout(()=>{held=true;buzz();menuP()},380)};['pointerup','pointercancel','pointerleave'].forEach(e=>q('smcom').addEventListener(e,()=>clearTimeout(lpT)));orb.oncontextmenu=e=>e.preventDefault();
q('smcom').onclick=()=>{if(held){held=false;return}shutP();fire()};
q('smcof').onclick=()=>{shutP();mode(md==='t'?'l':'t',1);buzz();toast(T.O[1]+(md==='t'?T.t:T.O[0])+' · '+T.O[2])};
addEventListener('pointerdown',e=>{if(!pop.hidden&&!pop.contains(e.target)&&!orb.contains(e.target))shutP()},true);
A.addEventListener('play',()=>mode(md));A.addEventListener('pause',()=>mode(md));A.addEventListener('emptied',()=>setTimeout(()=>mode(md),0));
document.body.classList.add('smcw');
mode(md);
// ---- ضبط التسميع: صوت التنبيه ودرجته، ومكان الزر، وآخر ما سُمِّع
const SK=['d','t','k','b','w','v','n'],opt=()=>({snd:'d',vol:1,hd:1,mk:1,sm:1,sn:0,vb:1,pos:0,...(V().o||{})}),setO=(k,x)=>{const v=V();(v.o=v.o||{})[k]=x;SV(v)},CV='vibrate'in navigator;
const place=()=>document.body.classList.toggle('smcl',!!opt().pos);place();
const segs=x=>x.g||[[x.a,x.p||x.b]],toAy=(s,a)=>{go(WL[ax(s,a)][3],false);paint()};
function sheet(){const o=opt(),h=HL(),seg=(id,L,c)=>`<div class="sg">${L.map((n,i)=>`<button data-${id}="${i}" aria-pressed="${i===c}">${n}</button>`).join('')}</div>`;
 open_(`<h2>${T.sg}</h2><h3>${T.sn}</h3><div class="row smck">${SK.map((k,i)=>k==='v'&&!CV?'':`<button class="b" data-sk="${k}" aria-pressed="${k===o.snd}">${T.sk[i]}</button>`).join('')}</div>${o.snd==='v'||o.snd==='n'?'':`<h3>${T.vl}</h3>${seg('vl',T.vk,o.vol)}`}
 ${(CV?[['vb',T.vb]]:[]).concat([['hd',T.hd],['mk',T.mk],['sm',T.smk]]).map(x=>`<label class="setc"><input type="checkbox" data-to="${x[0]}"${o[x[0]]?' checked':''}><span>${x[1]}</span></label>`).join('')}${CV?'':`<p class="smcn">${T.ni}</p>`}<h3>${T.sn2}</h3>${seg('sn',T.sk2,o.sn)}<h3>${T.pl}</h3>${seg('pl',T.pr,o.pos)}<p class="smcn">${T.nt}</p>
 ${h.length?`<h3>${T.ls}</h3><div class="smcl_">${h.slice(0,10).map((x,i)=>`<button data-th="${i}"><span>${segs(x).slice(0,3).map(g=>rng(...g)).join('، ')}</span><small>${AR(x.m)} ${T.mn}</small></button>`).join('')}</div><button class="b" id="smc-hs" style="width:100%">${T.se}</button>`:''}`);
 const S=q('sh'),re=()=>{const y=S.scrollTop;sheet();S.scrollTop=y};S.querySelectorAll('[data-sk]').forEach(b=>b.onclick=()=>{setO('snd',b.dataset.sk);re();ac();ring()});S.querySelectorAll('[data-vl]').forEach(b=>b.onclick=()=>{setO('vol',+b.dataset.vl);re();ac();ring()});S.querySelectorAll('[data-pl]').forEach(b=>b.onclick=()=>{setO('pos',+b.dataset.pl);place();re()});
 S.querySelectorAll('[data-to]').forEach(b=>b.onchange=()=>{setO(b.dataset.to,b.checked?1:0);if(b.dataset.to==='hd'&&X){X.hide=b.checked;redo();eye()}if(b.dataset.to==='sm')decoAll()});
 S.querySelectorAll('[data-th]').forEach(b=>b.onclick=()=>{shut();summ(h[+b.dataset.th],0)});S.querySelectorAll('[data-sn]').forEach(b=>b.onclick=()=>{setO('sn',+b.dataset.sn);re()});const hb=S.querySelector('#smc-hs');hb&&(hb.onclick=()=>{shut();hist()})}
// ---- البدء: الميكروفون يُفتح داخل الضغطة نفسها (شرط الآيفون)
// التنبيه يخرج من مشغّل الصوت العادي نفسه الذي يقرأ به القارئ، ومن ملف جاهز عالي الصوت، فلا يضيع والميكروفون مفتوح
let AC=null;const ac=()=>{try{AC=AC||new(window.AudioContext||window.webkitAudioContext)();AC.resume&&AC.resume()}catch(e){}prime()},SR=44100;
const tone=(d,f,l,g,at=0,ty=0)=>{const n=Math.round(l*SR),o=Math.round(at*SR);for(let i=0;i<n&&o+i<d.length;i++){const t=i/SR,p=Math.sin(2*Math.PI*f*t);d[o+i]+=g*Math.min(1,t/.006)*(ty?Math.min(1,(l-t)/.012)*Math.tanh(2.5*p):Math.exp(-5*t/l)*(p+.35*Math.sin(4*Math.PI*f*t)))}};
// التسجيلات الثلاثة حقيقية وبلا حقوق (CC0)، ومصادرها في tasmi/snd/SOURCES.txt
const FL={k:'knock',b:'bird',w:'drop'},WV={},dec=b=>new Promise((ok,no)=>{const C=window.OfflineAudioContext||window.webkitOfflineAudioContext;new C(1,SR,SR).decodeAudioData(b,ok,no)});
const wav=d=>{const b=new ArrayBuffer(44+d.length*2),v=new DataView(b),s=(o,x)=>[...x].forEach((c,i)=>v.setUint8(o+i,c.charCodeAt(0)));s(0,'RIFF');v.setUint32(4,36+d.length*2,true);s(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,SR,true);v.setUint32(28,SR*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);s(36,'data');v.setUint32(40,d.length*2,true);for(let i=0;i<d.length;i++)v.setInt16(44+i*2,Math.max(-1,Math.min(1,d[i]))*32767,true);return URL.createObjectURL(new Blob([b],{type:'audio/wav'}))};
const mkS=(k,v)=>{const id=k+v;return WV[id]||(WV[id]=(async()=>{let d;if(FL[k]){const r=await fetch(BASE+'snd/'+FL[k]+'.mp3');if(!r.ok)throw 0;const b=await dec(await r.arrayBuffer());d=b.getChannelData(0).slice()}else{d=new Float32Array(Math.round(SR*(k==='t'?.42:.95)));if(k==='t'){tone(d,1000,.15,1,0,1);tone(d,1000,.15,1,.23,1)}else{tone(d,880,.5,1);tone(d,1318,.7,.9,.16)}}
 let m=0;for(const x of d)m=Math.max(m,Math.abs(x));const g=[.3,.65,.98][v]/(m||1);for(let i=0;i<d.length;i++)d[i]=FL[k]?Math.tanh(3*d[i]/(m||1))*g*m:d[i]*g;return{u:wav(d),d}})().catch(e=>{delete WV[id];throw e}))};
const AL=new Audio();AL.preload='auto';let alP=0;
// يُفتح المشغّل داخل الضغطة (شرط الآيفون)، ويُجهَّز الصوت المختار قبل الحاجة إليه
const prime=()=>{const o=opt();if(o.snd!=='v'&&o.snd!=='n')mkS(o.snd,o.vol).catch(()=>{});if(alP)return;alP=1;AL.src=wav(new Float32Array(800));AL.dataset.u='';AL.play().catch(e=>{if(e.name==='NotAllowedError')alP=0})};
const viaAC=d=>{try{const b=AC.createBuffer(1,d.length,SR);b.getChannelData(0).set(d);const s=AC.createBufferSource();s.buffer=b;s.connect(AC.destination);s.start()}catch(e){}};
function ring(){const o=opt(),k=o.snd;if(k!=='v'&&k!=='n')mkS(k,o.vol).catch(()=>mkS('d',o.vol)).then(w=>{if(AL.dataset.u!==w.u){AL.dataset.u=w.u;AL.src=w.u}else AL.currentTime=0;AL.volume=1;return AL.play().catch(e=>{if(e.name!=='AbortError')viaAC(w.d)})}).catch(()=>{});
 if(k==='v'||k!=='n'&&o.vb)try{navigator.vibrate&&navigator.vibrate(k==='v'?[90,60,90]:[60,50,60])}catch(e){}}
let rgT=0;const beep=()=>{if(Date.now()-rgT<700)return;rgT=Date.now();ring()};
const REF=fetch(`matn/${RIW}-ref.json`).then(r=>{if(!r.ok)throw 0;return r.json()});REF.catch(()=>{});
const micE=e=>{const n=e&&e.name||'';return inApp()?{m:T.ia,cp:1,c:'IA'}:e===0?{m:T.ob,c:'NM'}:n==='NotReadableError'||n==='AbortError'||n==='TrackStartError'?{m:T.mb,c:'MB'}:e&&(e.reason==='denied'||n==='NotAllowedError'||n==='SecurityError')?{m:T.ed,c:'MD'}:{m:T.en2,c:n||'MN'}};
// ما يمنع التسميع على بعض الأجهزة يُقال بوضوح، قبل تنزيل الملف وبعده: متصفحات التطبيقات، والمتصفح القديم، والمساحة، والذاكرة
const inApp=()=>/FBAN|FBAV|FB_IAB|Instagram|Snapchat|musical_ly|TikTok|Line\/|MicroMessenger|Telegram|; wv\)/i.test(navigator.userAgent||'');
const simd=()=>{try{return WebAssembly.validate(new Uint8Array([0,97,115,109,1,0,0,0,1,5,1,96,0,1,123,3,2,1,0,10,10,1,8,0,65,0,253,15,253,98,11]))}catch(e){return false}};
const oldB=()=>!window.isSecureContext||!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia||typeof WebAssembly!=='object'||!simd()||!window.AudioWorkletNode||!(window.AudioContext||window.webkitAudioContext);
const engE=e=>{const n=e&&e.name||'',s=String(e&&e.message||e||'');if(n==='QuotaExceededError'||/quota/i.test(s))return{m:T.spc,c:'SP'};if(n==='ModelIntegrityError'){try{caches.delete('khadim-mushaf-tasmi')}catch(x){}return{m:T.el,c:'MI'}}if(navigator.onLine===false||n==='TilawaLoadError'||/fetch|network|load failed|import|NetworkError/i.test(s))return{m:T.el,c:'NET'};return{m:T.dv,c:(n||'ERR').slice(0,14)}};
const hid=v=>{document.body.classList.toggle('mhid',!!v);if(v)document.querySelectorAll('.mib[data-b]').forEach(e=>{e.src=e.dataset.b;delete e.dataset.b})},pre=v=>{document.body.classList.toggle('smcpre',v);hid(v||X&&X.hide)};
async function begin(){if(X)return;if(oldB()){fail(inApp()?{m:T.ia,cp:1,c:'IA'}:{m:T.ob,c:'OB'});return}let pr=null,st=null;ac();pre(!!opt().hd);words();
 // إذن الميكروفون أولًا، قبل أي تحميل
 try{if(!navigator.mediaDevices)throw 0;if(E)pr=E.prepareMicrophone();else{const C=new(window.AudioContext||window.webkitAudioContext)();C.resume();const s=navigator.mediaDevices.getUserMedia({audio:{channelCount:1,echoCancellation:false,noiseSuppression:false,autoGainControl:false}});s.catch(()=>{});pr={context:C,stream:s,release(){s.then(x=>x.getTracks().forEach(t=>t.stop()),()=>{});C.state==='closed'||C.close().catch(()=>{})}}}st=await pr.stream}catch(e){pr&&pr.release();fail(micE(e));return}
 try{if(!eng){ab=new AbortController();if(!V().ok)open_(`<h2>${T.ld}</h2><div id="smcd"><i></i></div><p id="smcm" style="text-align:center" role="status">0%</p>${V().ok?'':`<p class="smcn">${T.one}</p><p class="smcn">${T.nt}</p>`}<button class="b" id="smcc" style="width:100%">${T.ca}</button>`);const A=ab,cx=()=>{A.abort();pre(false);shut()};if(q('smcc')){q('smcc').onclick=cx;q('sh').querySelector('.x').onclick=cx}else toast(T.ld2);
   E=E||await import(BASE+'engine.js?v=31');try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch(e){}
   const g=await E.createTilawa({assetBase:BASE+'v6/',storage:E.cacheStorage('khadim-mushaf-tasmi'),telemetry:false,reference:await REF,signal:A.signal,onProgress:p=>{const b=q('smcd'),m=q('smcm');if(!b)return;const f=p.stage==='model'?p.fraction*.9:p.stage==='reference'?.9:.95;if(!p.fromCache||p.stage==='warmup')b.firstChild.style.width=f*100+'%';m.textContent=p.stage==='warmup'?T.ld2:Math.round(f*100)+'%'}});
   if(A.signal.aborted){pre(false);g.dispose();pr.release();return}eng=g;const v=V();v.ok=1;SV(v)}}
 catch(e){pr.release();if(ab&&ab.signal.aborted){pre(false);return}console.error(e);fail(engE(e));return}
 if(X){pr.release();return}q('smcd')&&shut();run(pr);pre(false)}
function fail(t){pre(false);RQ=null;const o=typeof t==='string'?{m:t}:t;open_(`<h2>${T.h}</h2><p style="font-size:18px;line-height:1.8">${o.m}</p>${o.c?`<p class="smcn" style="text-align:center">${T.rc}: ${o.c}</p>`:''}${o.cp?`<button class="b p" id="smc-cp" style="width:100%">${T.cp}</button>`:`<button class="b p" id="smc-b2" style="width:100%">${T.go}</button>`}`);if(o.cp)q('smc-cp').onclick=()=>{const u=location.href;(navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(u):Promise.reject()).then(()=>toast(T.cpd),()=>{prompt('',u)})};else q('smc-b2').onclick=openT}
// ---- أثناء التسميع: بلا تحديد مدى. المحرك يبدأ من الصفحة المفتوحة، ويلتقط أي موضع آخر في المصحف وحده
const _deco=deco;deco=function(r){_deco(r);if(X){hid(X.hide);dress(r)}};
const cls=(e,i)=>{const x=X,c=e.classList;if(i===undefined)return;c.toggle('smch',x.hide&&!x.seen.has(i)&&!(x.pk&&WL[i][0]+':'+WL[i][1]===x.pk));c.toggle('smcc',i===x.cu);c.toggle('smce',x.er.has(i));c.toggle('smck_',!x.er.has(i)&&(x.hint.has(i)||x.db.has(i)));c.toggle('smcq',!!x.q&&!x.er.has(i)&&[...x.q.values()].some(o=>o.i===i))};
const redo=()=>{hid(X&&X.hide);decoAll();const k=q('kda');k&&dress(k)},dress=r=>r.querySelectorAll('.wd').forEach(e=>cls(e,WI[e.dataset.k]));
const upd=i=>{const w=WL[i];if(!w)return;document.querySelectorAll(`.wd[data-k="${w[0]}:${w[1]}:${w[2]}"]`).forEach(e=>cls(e,i))};
const seenP=p=>two?Math.floor((p-1)/2)===Math.floor((cur-1)/2):p===cur;
const turn=i=>{const p=WL[i][3];X.tp=p;window.khKid&&khKid.turn(WL[i][0],WL[i][1],WL[i][2]);if(!seenP(p)){go(p,true);paint()}else if(wide){const e=book.querySelector(`.wd[data-k="${WL[i][0]}:${WL[i][1]}:${WL[i][2]}"]`);if(e){const r=e.getBoundingClientRect(),h=innerHeight-q('bb').offsetHeight;if(r.top<(document.body.classList.contains('ui')?q('bt').offsetHeight:0)+8||r.bottom>h*.85)e.scrollIntoView({block:'center',behavior:'smooth'})}}};
const say=(t,h)=>{const e=q('smct');if(e&&e.textContent!==t)e.textContent=t;const b=q('smc-w');b&&b.classList.toggle('smcp',!!h)};
const cnt=()=>{const e=q('smce');if(e){const n=X.all.filter(m=>m.c!==6).length;e.hidden=!n;e.textContent=AR(n)+' ✕'}};
const eye=()=>{const e=q('smc-h');if(e)e.lastChild.textContent=X.hide?T.sh:T.hi};
const show=(i,h)=>{if(!WL[i])return;X.seen.add(i);if(h)X.hint.add(i);upd(i)};
const PF_={},PL_={};WL.forEach((w,i)=>{if(!(w[3]in PF_))PF_[w[3]]=i;PL_[w[3]]=i});
const near_=(a,b)=>Math.abs(a-b)<=60,pol=()=>({confirm:{after:'delay',ms:350},confirmOmission:{afterWords:2},countSelfCorrections:true,minConfidence:opt().sn?.6:.5});
// جلسة المحرك تُعلَن من صفحة إلى 19 صفحة بعدها، وتتجدد عند الانتقال، ومعها آخر 8 ثوانٍ من الصوت
// يبدأ من الآية السابقة لموضع القارئ إن عُرف، وإلا فمن أول الصفحة
function decl(x,p,re){const c0=x.cu>=0&&!x.mv&&WL[x.cu][3]===p?begA(x.cu):-1,a=WL[c0>0?begA(c0-1):c0===0?0:rng_()?rng_()[0]:PF_[p]],b=WL[PL_[Math.min(NP,p+19)]],o=x.s,s=x.s=eng.startMemorization({from:{surah:a[0],ayah:a[1]},to:{surah:b[0],ayah:b[1]}},pol());x.dp=p;x.far=0;s.subscribe(e=>{if(X===x&&x.s===s)on1(x,e)});const q0=re?x.buf.slice():[];x.w8=o?q0:null;if(!o)return;const go_=()=>{try{o.dispose()}catch(e){}if(X!==x||x.s!==s)return;const l=x.w8;x.w8=null;l.forEach(f=>push(x,s,f))};o.idle().then(go_,go_)}
const push=(x,s,f)=>s.pushAudio(f,x.sr).catch(e=>{if(X===x&&x.s===s&&!x.end&&!(e&&e.name==='SessionEndedError')){console.error(e);if((x.rt=(x.rt||0)+1)>4)return finish(1);decl(x,x.cu<0?cur:WL[x.cu][3],1)}});
const TAP="registerProcessor('smc',class extends AudioWorkletProcessor{constructor(){super();this.b=new Float32Array(2048);this.n=0}process(i){const c=i[0][0];if(c){for(let k=0;k<c.length;k++){this.b[this.n++]=c[k];if(this.n===2048){this.port.postMessage(this.b.slice());this.n=0}}}return true}})";
async function mic(x,pr){let c=pr.context;const st=await pr.stream,u=URL.createObjectURL(new Blob([TAP],{type:'application/javascript'}));c.state==='suspended'&&c.resume();let src;try{src=c.createMediaStreamSource(st)}catch(e){const tr=st.getAudioTracks&&st.getAudioTracks()[0],r=tr&&tr.getSettings&&tr.getSettings().sampleRate;if(!r)throw e;const c2=new(window.AudioContext||window.webkitAudioContext)({sampleRate:r}),rl=pr.release;try{c.close()}catch(e2){}c=c2;pr.context=c2;pr.release=()=>{try{rl&&rl.call(pr)}catch(e3){}c2.state==='closed'||c2.close().catch(()=>{})};c2.resume&&c2.resume();src=c2.createMediaStreamSource(st)}await c.audioWorklet.addModule(u);URL.revokeObjectURL(u);const n=new AudioWorkletNode(c,'smc'),z=c.createGain();z.gain.value=0;src.connect(n);n.connect(z).connect(c.destination);x.sr=c.sampleRate;const mx=Math.ceil(8*x.sr/2048);
 n.port.onmessage=e=>{if(X!==x||x.end)return;const f=e.data;let a=0;for(let i=0;i<f.length;i+=2)a+=f[i]*f[i];x.buf.push(f);if(x.buf.length>mx)x.buf.shift();x.w8?x.w8.push(f):push(x,x.s,f);level(x,10*Math.log10(a*2/f.length+1e-12))}}
async function run(pr){const o=opt(),p=cur;
 words();X={cu:-1,seen:new Set(),er:new Map(),db:new Set(),all:[],hint:new Set(),hc:0,hide:!!o.hd,t0:Date.now(),vo:0,lt:0,ws:Date.now(),nag:0,hold:0,jp:null,bk:null,sg:[],buf:[],sl:Date.now(),qs:0,tp:p,pr};const x=X;
 document.body.classList.remove('nofr');document.body.classList.add('smc','ui');if(edit)q('t-x').click();const bb=q('bb');bb.classList.add('smcb');bb.querySelectorAll('.smcx').forEach(e=>e.remove());const rt=LN==='ar'||LN==='ur';
 bb.insertAdjacentHTML('beforeend',`<i class="smcx smcz"></i><div id="smcs" class="smcx"><b id="smct" role="status">${G2()}</b><button type="button" id="smcb" hidden></button><span class="er" id="smce" hidden></span></div>`+[['smc-w',T.w,rt?'M15 5l-7 7 7 7':'M9 5l7 7-7 7'],['smc-y',T.a,rt?'M18 5l-7 7 7 7M11 5l-7 7 7 7':'M6 5l7 7-7 7M13 5l7 7-7 7'],['smc-h',X.hide?T.sh:T.hi,'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z'],['smc-s',T.gs,'M4 7h10M18 7h2M4 17h2M10 17h10M14 7a2 2 0 1 0 4 0 2 2 0 1 0-4 0zM6 17a2 2 0 1 0 4 0 2 2 0 1 0-4 0z']].map(b=>`<button class="ic smcx" id="${b[0]}">${ico(b[2])}<span>${b[1]}</span></button>`).join(''));
 q('smc-w').onclick=()=>hint(0);q('smc-y').onclick=()=>hint(1);q('smc-h').onclick=()=>{X.hide=!X.hide;eye();redo()};q('smc-s').onclick=()=>sheet();q('smcb').onclick=peek;mode(md);try{history.pushState({smc:1},'')}catch(e){}
 if(LS.g('tm',0)){const b=document.querySelector('#tms [data-tm="0"]');b&&b.click()}layout();redo();window.MU&&MU.arm();
 try{navigator.wakeLock.request('screen').then(w=>{X===x?x.wl=w:w.release()},()=>{})}catch(e){}
 try{decl(x,p);await mic(x,pr);x.m=1}catch(e){console.error(e);pr.release();close();fail({m:T.ex,c:(e&&e.name||'MIC').slice(0,14)})}}
const errAdd=(x,i,c,to)=>{x.all.push({i,c,t:Date.now()});x.er.set(i,{c,to})};
const alarm=(x,c,i,m)=>{barOn();beep();x.hold=Date.now()+3000;say(m||T.al[c]+': '+nm(WL[i][0],WL[i][1]));cnt()};
function on1(x,e){if(X!==x||x.end)return;
 if(e.type==='position'&&e.state==='locked'&&e.observed[0]){let i=ix(e.observed[0].word);const p=x.cu,K=rng_();if(i===undefined)return;const now=Date.now();
  if(p<0&&K&&(i<K[0]||i>K[1])){const k=twin(i,K[0],K[1]);if(k<0){x.os=(x.os||0)+1;if(x.os>=4)off(x,i,-1);return}i=k}
  if(p<0&&!K&&!seenP(WL[i][3])){const v=two?cur-(cur%2?0:1):cur,k=twin(i,PF_[v]===undefined?PF_[cur]:PF_[v],PL_[two&&PL_[v+1]!==undefined?v+1:cur]);if(k>=0)i=k}
  if(p>=0&&i!==p){const k=near_(i,p)?i>p&&i<=p+3?-1:twin(i,p+1,p+3):twin(i,p,p+8);if(k>=0)i=k}
  if(i===p){x.vo=0;x.ws=now;x.jh=x.bg=null;return}
  if(p>=0&&near_(i,p)&&!free(x,K)&&gate(x,p,i))return;
  if(K&&p>=K[0]&&i>K[1]&&near_(i,p)&&K[1]-p<4){for(let j=p+1;j<=K[1];j++)show(j);return rqEnd()}
  if(p<0||!near_(i,p)){ // موضع جديد بعيد: أول البدء، أو انتقال
   if(p>=0){if(!x.fj||!near_(i,x.fj.i)){x.fj={i,n:0,from:p,t:now};return}if(++x.fj.n<2||!free(x,K)&&now-x.fj.t<600){x.fj.i=i;x.vo=0;return}
    if(!x.mv){const h=K?-1:home_(x,i,p);if(h<0&&!free(x,K))return off(x,i,p);const g=x.sg.pop();for(let k=Math.min(g?g[0]:x.r0,x.r0);k<=p;k++){x.seen.delete(k);x.er.delete(k)}x.all=x.all.filter(m=>m.i<x.r0||m.i>p+1);if(h>=0){x.fj.i=h;x.rh=1}else redo()}
    x.all=x.all.filter(m=>{const k=now-m.t>15000||Math.abs(m.i-p)>3;if(!k)x.er.delete(m.i);return k});
    }
   const f=x.fj;x.fj=null;x.jp=x.bk=x.jh=null;const st=f?Math.min(i,f.i):i;x.r0=st;x.n0=x.rh?9:0;x.mv=0;let a=st;const w0=ax(WL[i][0],WL[i][1]);if(st-w0<=8)a=w0;if(K&&p<0&&a>K[0]&&st-K[0]<=5)a=K[0];for(let j=a;j<i;j++)show(j);x.sg.push([a,i]);if(x.rh){x.rh=0;redo()}}
  else{x.fj=x.jh=x.bg=null;if(i>p&&i-p<4)x.n0=(x.n0||0)+1;if(x.n0>2)x.mv=0;if(i<x.r0)x.r0=i;if(i>p)for(let j=p+1;j<i;j++)show(j);if(i<p)rbk(x,p,i);back(x,p,i);const g=x.sg[x.sg.length-1];g[0]=Math.min(g[0],i);g[1]=Math.max(g[1],i)}
  if(x.aw){const k=x.pk;x.aw=x.pk=null;x.hold=0;offUI(false);if(k)redo()}x.vo=0;x.nag=0;x.rd=0;if(!x.fj)x.pw=now;x.ws=now;x.cu=i;show(i);upd(p);turn(i);if(now>x.hold)say(nm(WL[i][0],WL[i][1]));cnt();
  const pg=WL[i][3];if(pg<x.dp||pg>x.dp+17){if(++x.far>=3)decl(x,pg,1)}else x.far=0}
 else if(e.type==='checker'&&e.location)ck(x,e)}
// أحكام المحرك: المؤكَّد، والكلمة المتروكة بمجرد تجاوزها، والمشكوك فيه في الدقة العالية، والخطأ الذي رجع القارئ فصحّحه (يبقى خطأ)
const ECL=['wrong_word','omitted_word','added_word','skipped_passage'];
function ck(x,e){const c=ECL.indexOf(e.errorClass),i=ix(e.location),st=e.state,now=Date.now(),S=x.su||(x.su=new Map()),ids=x.ids||(x.ids=new Map());if(c<0||i===undefined)return;
 if(st!=='suspected'&&x.q&&x.q.has(e.id)){const k=x.q.get(e.id).i;x.q.delete(e.id);upd(k)}
  if(st==='suspected'){const o=S.get(e.id);if(o)o.i=i;else S.set(e.id,{i,c,t:now});if(c<2&&x.cu>=0&&i>=x.cu-3&&i<=x.cu+2&&!x.er.has(i)&&!x.aw){(x.q||(x.q=new Map())).set(e.id,{i,t:now});upd(i)}return}
 if(st==='resolved'){const r=x.rb;if(r&&now-r.t<5000&&i>=r.to-1&&i<=r.from+1){if(c!==2&&!ids.has(e.id)&&!x.er.has(i))take(x,e.id,i,c);return}if(c!==2)(x.pd||(x.pd=new Map())).set(e.id,{i,c,t:now});return}
 // ما لم يُسمع بوضوح لا يُتهم فيه القارئ: يُلوَّن بالبرتقالي بلا صوت، ولا يُحسب خطأ
 if(st==='uncertain'){drop(x,e.id);if(!opt().sn&&c<2&&(e.confidence||0)>=.7&&x.cu>=0&&i>=x.r0&&i<=x.cu+1&&i>=x.cu-8&&!x.aw&&!x.er.has(i)&&!x.db.has(i)&&!x.hint.has(i)){x.db.add(i);x.all.push({i,c:6,t:now});show(i)}return}
 if(ids.has(e.id))return;
 if(x.cu<0||!near_(i,x.cu)&&c!==3||Math.abs(i-x.cu)>400)return;
 if(x.aw||x.jh&&i>x.cu+2||c!==3&&i<x.r0)return;
 if(c===2&&x.rb&&now-x.rb.t<8000&&i>=x.rb.to-4&&i<=x.rb.from+2)return;
 if(c===3){if(x.jh)return;let a=Math.max(i,x.r0);while(a<=x.cu&&x.seen.has(a))a++;if(a>x.cu)return;ids.set(e.id,a);return miss(x,a,x.cu)}
 if(x.er.has(i)||x.hint.has(i)&&c<2)return;if(c===2){(x.pa||(x.pa=[])).push({id:e.id,i,t:now});return}take(x,e.id,i,c)}
const take=(x,id,i,c)=>{x.ids.set(id,i);errAdd(x,i,c);show(i);alarm(x,c,i)};
const drop=(x,id)=>{const i=x.ids&&x.ids.get(id);if(i===undefined)return;x.ids.delete(id);const m=x.er.get(i);if(m&&m.c===3)return;x.er.delete(i);x.all=x.all.filter(m=>m.i!==i);upd(i);cnt()};
// رجوع القارئ إلى ما قبل موضعه: ما صحّحه بعد الرجوع يُحسب خطأ، وما رفعه المحرك بلا رجوع يُزال بعد قليل
function rbk(x,p,i){const n=Date.now(),r=x.rb;x.rb=r&&n-r.t<3000&&i<r.to?{t:n,from:r.from,to:i}:{t:n,from:p,to:i};if(x.pd)for(const[id,o]of[...x.pd])if(n-o.t<6000&&o.i>=x.rb.to-1&&o.i<=x.rb.from+1){x.pd.delete(id);if(!x.ids.has(id)&&!x.er.has(o.i))take(x,id,o.i,o.c);else if(x.ids.has(id))x.ids.set('k'+id,1)}}
const pdTick=x=>{const n=Date.now();if(x.q)for(const[id,o]of[...x.q])if(n-o.t>4000){x.q.delete(id);upd(o.i)}if(x.pa&&x.pa.length){const r=x.rb;x.pa=x.pa.filter(o=>{if(r&&r.t>=o.t-1500&&o.i>=r.to-4&&o.i<=r.from+2)return false;if(n-o.t<1800)return true;if(!x.ids.has(o.id)&&!x.er.has(o.i))take(x,o.id,o.i,2);return false})}if(!x.pd)return;for(const[id,o]of[...x.pd])if(n-o.t>6000){x.pd.delete(id);if(x.ids&&x.ids.has(id)&&!x.ids.has('k'+id))drop(x,id)}};
// دخل في موضع آخر أو ترك آية: ينبّه ويثبت في مكانه، ولا يتحرك معه، حتى يرجع إلى موضعه (ولا ينتقل الكبير إلا بتقليب الصفحة باليد، أو بإنهاء التسميع وبدئه من جديد)
const TW={ar:{in:'انْتَقَلْتَ إِلَى ',ot:'دَخَلْتَ فِي مَوْضِعٍ آخَر. ',bk:'ارْجِعْ إِلَى ',sk:'تَرَكْتَ بَيْتًا. ',nc:'لَمْ تُكْمِلِ الْبَيْت. ',rg:'ابْدَأْ مِنْ '}}[LN];
let TX=null;const words=()=>{if(!TX)TX=WL.map(w=>WG[w[0]+':'+w[1]+':'+w[2]][0].normalize('NFC').replace(/[^\u0621-\u064a\u0671]/g,''))};
const same=(i,k)=>TX&&TX[i]&&TX[i]===TX[k]&&TX[i-1]===TX[k-1];
// الكلمات المتطابقة في موضعين (المتشابه) تُحسب للموضع الذي هو فيه، ولا يُنبَّه إلا حين يفترقان
const twin=(i,a,b)=>{for(let k=a;k<=b;k++)if(same(i,k))return k;return-1};
let RQ=null;const rqK=()=>RQ?RQ.l[RQ.k]:window.khKid&&khKid.rng&&khKid.rng();
const rng_=()=>{const K=window.MTR;return K?[ax(K[0],K[1]),lastOf(K[0],K[2])]:null};
const G2=()=>{const K=window.MTR;return K?RQ?T.rqa+' ('+AR(RQ.k+1)+'/'+AR(RQ.l.length)+'): '+nm(K[0],K[1]):TW.rg+nm(K[0],K[1]):T.go2};
// انتهت آية من آيات الأخطاء: ينتقل إلى التالية بلا توقف، وبعد آخرها الملخص
const rqEnd=()=>{const x=X;if(!RQ||RQ.k>=RQ.l.length-1)return finish();RQ.k++;const K=RQ.l[RQ.k],p=WL[ax(K[0],K[1])][3];x.cu=-1;x.aw=null;x.pk=null;x.jh=x.bg=x.fj=null;x.os=0;x.hold=0;offUI(false);if(!seenP(p)){go(p,false);paint()}x.tp=p;decl(x,p);redo();say(G2(),1)};
const offUI=v=>{const e=q('smcs'),b=q('smcb');e&&e.classList.toggle('off',v);if(b){b.hidden=!v||!!window.khKid;b.textContent=X&&X.pk?T.bk2:T.vw}},toHome=x=>{const k=Math.min(x.cu+1,WL.length-1);if(x.cu>=0&&!seenP(WL[k][3])){go(WL[k][3],false);paint()}};
// يعرض الموضع الذي انتقل إليه، و«رجوع» ترده. ولو أكمل من موضعه الصحيح رجعت الصفحة وحدها
function peek(){const x=X;if(!x||!x.aw)return;if(x.pk){x.pk=null;x.tp=WL[Math.min(x.cu+1,WL.length-1)][3];go(x.tp,false);paint();redo()}else{const w=WL[x.aw.i];x.pk=w[0]+':'+w[1];x.tp=w[3];go(w[3],false);paint();redo();font(w[3]).then(()=>flash(w[0],w[1])).catch(()=>{})}offUI(true)}
function off(x,i,p,sk){const n=Date.now(),w=WL[p+1]||WL[p],m=p<0?TW.rg+nm(...WL[rng_()[0]]):(sk?w[2]>1?TW.nc:TW.sk:WL[i]?TW.in+nm(WL[i][0],WL[i][1])+'. ':TW.ot)+TW.bk+nm(w[0],w[1]);x.vo=0;x.nag=0;x.ws=n;
 // دخوله في موضع آخر خطأ واحد: ما حُسب كلمات مختلفة وهو ينتقل يُرفع
 if(!x.aw&&p>=0&&!sk)x.all=x.all.filter(e=>{const k=!(e.c<3&&n-e.t<14000&&Math.abs(e.i-p)<=4);if(!k){x.er.delete(e.i);upd(e.i)}return k});
 if(!x.aw&&p>=0){const k=sk?p+1:p;if(!x.all.some(e=>e.i===k&&e.c===(sk?3:4)))x.all.push({i:k,c:sk?3:4,t:n,to:i})}
 if(!x.aw||n-x.aw.b>4000){barOn();beep();setTimeout(()=>{if(X===x&&x.aw)beep()},950);x.aw={i,b:n}}else if(!x.pk)x.aw.i=i;x.aw.r=0;x.hold=n+4000;say(m,1);offUI(true);cnt()}
// بعد ثلاث كلمات متتابعة يُقفل الموضع، فلا يخرج منه. ولا يُفتح إلا بتقليب الصفحة باليد
const free=(x,K)=>!K&&(!!x.mv||(x.n0||0)<3);
// بدأ من موضع متشابه فأخطأ البرنامج في تحديده: كل ما قُرئ حتى الآن يوافق الموضع الآخر أيضًا، فينتقل إليه بلا تنبيه
function home_(x,i,p){const a=x.r0;if(!TX||a===undefined||p-a>80)return-1;for(let c=0;c<=3;c++){const m=p-c-a+1;if(m<2)break;for(let j=i-1;j>i-16&&j-m+1>=0;j--){let bad=0;for(let k=0;k<m&&bad<=m/9;k++)if(TX[j-k]===undefined||TX[j-k]!==TX[p-c-k])bad++;if(bad<=m/9)return j-m+1}}return-1}
// التتبع محبوس في الآية: لا يدخل التالية إلا بعد إتمامها، ولا يرجع إلا إلى الآية الحالية أو السابقة، وبتأكيد. والقفزة المفردة تُهمل، ولا تترك فراغًا
const begA=i=>ax(WL[i][0],WL[i][1]);
function gate(x,p,i){const n=Date.now(),Z=lastOf(WL[p][0],WL[p][1]),b=begA(p),P=b?begA(b-1):0;
 if(i>p){x.bg=null;let un=0;for(let j=p+1;j<i;j++)if(!x.seen.has(j))un++;
  if(!un||(i<=Z?un<=3:Z-p<=1&&i<=Z+3))return false;
  const h=x.jh;x.vo=0;x.ws=n;if(!h||i<h.l-2||i>h.l+8){x.jh={s:i,l:i,n:0};return true}
  if(i<=h.l)return true;h.l=i;h.n++;
  if(h.n>=2&&(i<=Z||Z-p<=2&&un<=5))return false;
  // مضى في القراءة صراحةً بعد التنبيه: يلحق به، وما تركه وحده يُحسب
  if(h.n>=12&&!rng_()){const s=h.s;x.jh=null;for(let k=s;k<i;k++)show(k);x.all=x.all.filter(m=>!(m.i===p+1&&m.c===3));miss(x,p+1,s);return false}
  if(h.n>=3||h.n>=1&&i>Z)off(x,i,p,1);return true}
 x.jh=null;x.vo=0;x.ws=n;if(i>=b)rbk(x,p,i);const g=x.bg;if(!g||i<g.l-1||i>g.l+5){x.bg={l:i,n:0};return true}
 if(i>g.l){g.l=i;g.n++}if(i<P&&!rng_()){if(g.n<1)return true;off(x,i,p);return true}if(g.n<(i>=b?1:i>=P?2:4))return true;return false}
function miss(x,a,b){const f=ax(WL[a][0],WL[a][1]);if(a-f<3&&f>=x.r0&&b>lastOf(WL[a][0],WL[a][1]))a=f;let old=null;for(const[k,m]of x.er)if(m.c===3&&!m.of&&a<=m.to&&b>=k){old=k;break}
 if(old===null)for(const k of[...x.er.keys()])if(k>=a&&k<b){x.er.delete(k);x.all=x.all.filter(m=>m.i!==k)}
 const hd=old===null?a:Math.min(a,old),to=old===null?Math.max(a,b-1):x.er.get(old).to;if(old!==null)x.all.forEach(m=>{if(m.i===old)m.i=hd});else x.all.push({i:a,c:3,t:Date.now()});for(let k=hd;k<=to;k++){x.er.set(k,k===hd?{c:3,to}:{c:3,of:1});show(k)}if(old===null)alarm(x,3,a);else cnt()}
// الرجوع لإعادة المقطع: يُخفى ما بعد موضعه من جديد ليُسمَّع مرة أخرى
function back(x,p,i){if(i<p-9)x.bk={i,n:0};else if(x.bk){if(i>p&&++x.bk.n>=3){for(let k=i+1;k<i+400&&WL[k];k++){if(x.er.has(k))continue;x.seen.delete(k);x.hint.delete(k)}for(let k=x.bk.i;k<=i;k++){const m=x.er.get(k);if(m&&m.c===2){x.er.delete(k);x.all=x.all.filter(z=>z.i!==k)}}x.bk=null;redo()}else if(i<p&&i<x.bk.i)x.bk.i=i}}
// قراءة مستمرة بلا تقدّم: تنبيه. والسكوت الطويل: زر «كلمة» ينبّه بهدوء. وتغيير الصفحة باليد: يستعد للصفحة الجديدة
function level(x,lv){if(X!==x)return;const n=Date.now(),d=Math.min(200,n-(x.lt||n));x.lt=n;orb.style.setProperty('--v',Math.max(0,Math.min(1,(lv+52)/34)).toFixed(2));
 x.fl=x.fl===undefined?lv:lv<x.fl?lv*.3+x.fl*.7:x.fl+.004*d/20;if(lv>Math.max(-48,x.fl+12)){x.vo+=d;x.qs=n;x.lv=n}
 if(cur!==x.tp&&!seenP(x.tp)&&n-x.ws>1500&&n-(x.lv||0)>700){x.tp=cur;x.ws=n;x.mv=1;if(x.aw){x.aw=null;x.hold=0;offUI(false)}decl(x,cur);say(G2())}
 if(n-Math.max(x.ws,x.lv||0)>240000)return finish();
 {const K=x.cu>=0&&(rng_()||[0,WL.length-1]);if(K&&x.cu>=K[1]&&!x.aw&&n-Math.max(x.ws,x.lv||0)>(RQ?1500:2500))return rqEnd()}
 // خرج عن موضعه ثم سكت: يعود الاستماع إلى موضعه، فيكمل وحده بلا ضغط
 if(x.aw&&!x.aw.r&&x.cu>=0&&n-(x.lv||0)>450){x.aw.r=1;decl(x,WL[x.cu][3])}
 pdTick(x);if(x.cu>=0&&!x.aw&&!x.fin&&x.h30!==x.cu&&n-x.ws>30000){x.h30=x.cu;hint(0,2);return}
 if(x.nag||x.aw)return;if(x.cu<0){if(x.vo>14000){x.nag=1;say(G2(),0)}return}
 if(x.vo>3500&&!x.rd){x.rd=1;const B=x.buf;x.buf=B.slice(-Math.ceil(4*x.sr/2048));decl(x,WL[x.cu][3],1);x.buf=B}
 if(x.vo>6500){x.nag=1;beep();say(T.st,1)}else if(n-x.ws>7000&&x.vo<1500){x.nag=2;say(T.st,1)}}
function hint(all,how){const x=X;const aw=!!x.aw;if(aw)toHome(x);const kd=window.khKid&&khKid.at();let i=x.cu>=0&&seenP(WL[x.cu][3])&&(!kd||WL[x.cu][0]===kd[0]&&WL[x.cu][1]===kd[1])?x.cu+1:kd?ax(...kd):PF_[cur];while(WL[i]&&x.seen.has(i))i++;if(!WL[i])return;x.hc++;x.vo=0;x.ws=Date.now();x.nag=0;const a=WL[i];if(!aw&&!x.all.some(m=>m.i===i&&m.c===5))x.all.push({i,c:5,t:Date.now(),au:how===2});do{show(i,1);i++}while(all&&WL[i]&&WL[i][0]===a[0]&&WL[i][1]===a[1]);turn(i-1);if(!aw){say((how===2?T.hw+': ':'')+nm(a[0],a[1]));cnt()}}
// الأشرطة بقانون المصحف نفسه: لمسة تظهرها ولمسة تخفيها، وتختفي وحدها بعد 10 ثوانٍ. ويبقى صف التسميع وحده، والصفحة تأخذ باقي الشاشة
const _lay=layout;layout=function(){if(X)document.documentElement.style.setProperty('--smcbh',q('bb').offsetHeight+'px');_lay()};
function close(){const x=X;X=null;x.cu>=0&&rng_()&&x.cu>=rng_()[1]-2?khMatn.done():(window.MTR=null);try{if(history.state&&history.state.smc){skP=1;history.back()}}catch(e){}try{x.wl&&x.wl.release()}catch(e){}try{x.pr.release()}catch(e){}RQ=null;document.body.classList.remove('smc','smchb','mhid');orb.style.removeProperty('--v');mode(md);const b=q('bb');b.classList.remove('smcb');b.querySelectorAll('.smcx').forEach(e=>e.remove());document.querySelectorAll('.wd').forEach(e=>e.classList.remove('smch','smcc','smce','smck_'));document.body.classList.add('ui');layout();window.MU&&MU.arm()}
async function finish(bad){const x=X;if(!x||x.end||x.fin)return;x.fin=1;
 // آخر الأحكام المعلّقة تُحسم قبل الإغلاق
 say(T.ld2);try{x.pr.stream.then(s=>s.getTracks().forEach(t=>t.stop()));await Promise.race([x.s.end(),new Promise(r=>setTimeout(r,3000))])}catch(e){}if(X!==x)return;x.end=1;try{x.s.dispose()}catch(e){}
 const G=x.sg.filter(g=>g[1]-g[0]>=2),M=x.all.slice().sort((a,b)=>a.i-b.i),mk=opt().mk,ay=new Set();G.forEach(g=>{for(let i=g[0];i<=g[1];i++)ay.add(WL[i][0]+':'+WL[i][1])});const R=G.map(g=>[[WL[g[0]][0],WL[g[0]][1]],[WL[g[1]][0],WL[g[1]][1]]]);
 const rec={t:Date.now(),g:R.slice(-12),m:M.filter(m=>m.c!==6).length,n:x.hc,y:ay.size,d:Math.round((Date.now()-x.t0)/1000),e:M.slice(0,300).map(enc)};
 if(G.length){const v=HG();v[rec.t]=rec;const k=Object.keys(v).sort((a,b)=>b-a);k.slice(100).forEach(z=>delete v[z]);HS(v);
  if(mk&&M.length){M.forEach(m=>{if(m.c===6)return;const w=WL[m.i],key=w[0]+':'+w[1]+':'+w[2],o=mine[key];if(!o)mine[key]={n:T.t+': '+lab(m),d:Date.now()};else if(o.n&&o.n.indexOf(T.t+':')===0){o.c=(o.c||1)+1;o.d=Date.now()}});LS.s('mine',mine)}}
 close();if(window.khKid&&G.length)khKid.done([...ay].map(k=>k.split(':').map(Number)).filter(([s,a])=>{const f=ax(s,a),l=lastOf(s,a);for(let i=f;i<=l;i++)if(x.er.has(i)||x.hint.has(i)||!x.seen.has(i))return false;return true}));if(bad)return fail(T.ex);if(!G.length)return;
 summ(rec,1)}
// ملخص الجلسة: «أخطائي» موضعًا موضعًا، وكل موضع يفتح في المصحف، وشريط صغير يتنقل بين الأخطاء ويرجع إلى الملخص. ويُحفظ مع كل جلسة
const lab=m=>m.c===4&&WL[m.to]?T.mv+' '+nm(WL[m.to][0],WL[m.to][1]):m.c===5?T.hw:m.c===6?T.du:T.er[m.c]||T.er[0];
const enc=m=>{const w=WL[m.i],r=[w[0],w[1],w[2],m.c];if(m.to!==undefined&&WL[m.to]){const z=WL[m.to];r.push(z[0],z[1],z[2])}return r};
const dcd=r=>({i:WI[r[0]+':'+r[1]+':'+r[2]],c:r[3],to:r.length>4?WI[r[4]+':'+r[5]+':'+r[6]]:undefined});
const snip=i=>{const w=WL[i];return[...Array(Math.min(3,lastOf(w[0],w[1])-i+1))].map((_,j)=>(WG[w[0]+':'+w[1]+':'+(w[2]+j)]||[''])[0]).join(' ')};
const dt=t=>{try{return new Date(t).toLocaleString(LN,{weekday:'long',day:'numeric',month:'long',hour:'numeric',minute:'2-digit'})}catch(e){return new Date(t).toLocaleString()}};
const RT=LN==='ar'||LN==='ur';let RV=null;
function summ(r,fresh){const E=(r.e||[]).map(dcd).filter(m=>m.i!==undefined),Gs=[],K={};
 E.forEach(m=>{const w=WL[m.i],k=w[0]+':'+w[1];let g=K[k];if(!g){g=K[k]={s:w[0],a:w[1],i:m.i,l:[],to:null};Gs.push(g)}g.l.push(m);if(m.to!==undefined&&g.to===null)g.to=m.to});
 const tg=[];tg.w=[];tg.l=[];Gs.forEach(g=>{g.ti=tg.length;tg.push(g.i);tg.w.push(g.l);tg.l.push([...new Set(g.l.map(lab))].join('، '));if(g.to!==null){g.tt=tg.length;tg.push(g.to);tg.w.push(null);tg.l.push(T.wt)}});
 open_(`<h2>${fresh?T.sv:dt(r.t)}</h2><p style="text-align:center">${(r.g||[]).map(g=>rng(...g)).join('، ')}</p><div class="smcr">${r.y?`<div><b>${AR(r.y)}</b>${T.ac}</div>`:''}<div><b>${AR(r.m||0)}</b>${T.mn}</div><div><b>${AR(r.n||0)}</b>${T.hn}</div></div>${Gs.length?`<h3>${T.mx} · ${AR(Gs.length)} ${T.pl2}</h3><p class="smcn">${T.tm}${fresh&&opt().mk?'. '+T.md:''}</p><div class="smcl_">${Gs.map(g=>`<div class="smcg"><button data-ti="${g.ti}"><span style="font-family:RW;font-size:22px" dir="rtl">${snip(g.i)}</span><small><b>${nm(g.s,g.a)}</b> · ${(n=>n?NE(n)+'<br>':'')(g.l.filter(m=>m.c!==6).length)}${[...new Set(g.l.map(lab))].join('، ')}</small></button>${XB(`data-dx="${g.s}:${g.a}"`,T.dx)}${g.to!==null?`<button class="smcto" data-ti="${g.tt}">${T.wt}: ${nm(WL[g.to][0],WL[g.to][1])}</button>`:''}</div>`).join('')}</div>`:(r.m?'':`<p style="text-align:center;font-size:19px">${r.n?'':T.no}</p>${fresh===1&&!r.n&&window.khPrH?khPrH():''}`)}${Gs.length&&!window.khKid&&!window.khMatn?`<button class="b" id="smc-rq" style="width:100%;margin-bottom:8px">${T.rq}<br><small style="font-weight:400">${T.rqt}</small></button>`:''}<button class="b p" id="smc-ok" style="width:100%">${T.ok}</button>`);
 {const b=q('smc-rq');if(b)b.onclick=()=>{const L=[...new Set(Gs.map(g=>g.s+':'+g.a))].map(k=>k.split(':').map(Number)).sort((a,b)=>ax(a[0],a[1])-ax(b[0],b[1])).slice(0,60).map(([s,a])=>[s,a,a]);if(!L.length)return;shut();rvx();RQ={l:L,k:0};const p=WL[ax(L[0][0],L[0][1])][3];go(p,false);paint();setTimeout(()=>{if(RQ&&!X){mode('t');openT()}},250)}}
 q('sh').querySelectorAll('[data-dx]').forEach(b=>b.onclick=()=>{const S=q('sh'),y=S.scrollTop,n=delE(r.t,b.dataset.dx);if(n){summ(n,fresh);S.scrollTop=y}});
 q('smc-ok').onclick=()=>{shut();rvx();if(fresh===1&&window.khKid)khKid.closed()};Gs.forEach(g=>font(WL[g.i][3]).catch(()=>{}));
 q('sh').querySelectorAll('[data-ti]').forEach(b=>b.onclick=()=>{const o=RV?RV.o:cur;shut();rev(tg,+b.dataset.ti,r,o,fresh?2:0)})}
function rev(tg,k,r,o,f){RV={tg,k,r,o,f};const i=tg[k],w=WL[i];go(w[3],false);paint();font(w[3]).catch(()=>{});RVM=mkOf(tg,k);mkAll();[350,1100].forEach(d=>setTimeout(()=>{if(RV&&RV.k===k){mkAll();rvPos(w)}},d));
 let b=q('smcrv');if(!b){b=document.createElement('div');b.id='smcrv';document.body.append(b);window.khDrag&&khDrag(b,{on:()=>rvU=1})}
 b.innerHTML=`<button type="button" data-v="-1" aria-label="‹">${ico(RT?'M9 5l7 7-7 7':'M15 5l-7 7 7 7')}</button><span><b>${nm(w[0],w[1])}</b><small>${tg.l&&tg.l[k]?tg.l[k]+' · ':''}${AR(k+1)} ${T.of} ${AR(tg.length)}</small></span><button type="button" data-v="1" aria-label="›">${ico(RT?'M15 5l-7 7 7 7':'M9 5l7 7-7 7')}</button><button type="button" class="rb" data-v="0">${ico('M9 14l-5-5 5-5M4 9h10a6 6 0 0 1 0 12h-2')}<b>${T.bk2}</b></button>`;
 b.querySelectorAll('[data-v]').forEach(e=>e.onclick=()=>{const v=+e.dataset.v,z=RV;if(!z)return;if(!v){rvx();go(z.o,false);paint();summ(z.r,z.f);return}rev(tg,(z.k+v+tg.length)%tg.length,r,o,f)})}
// يقف أعلى الصفحة أو أسفلها بحسب مكان الآية، ومن سحبه بقي حيث وضعه
let rvU=0;function rvPos(w){const b=q('smcrv');if(!b||rvU)return;const L=[...document.querySelectorAll(`.wd[data-k^="${w[0]}:${w[1]}:"]`)].map(e=>e.getBoundingClientRect()).filter(z=>z.width&&z.right>0&&z.left<innerWidth);if(!L.length)return;const m=Math.max(...L.map(z=>z.bottom)),t=Math.min(...L.map(z=>z.top)),h=b.offsetHeight,lo=innerHeight-86-h;const up=m>lo-12&&t>h+80;b.classList.toggle('up',up);if(up)b.style.top=(document.body.classList.contains('ui')?q('bt').offsetHeight:0)+10+'px';else b.style.top=''}
const rvx=()=>{RV=null;rvU=0;RVM=null;mkAll();const b=q('smcrv');b&&b.remove()};
// العلامة: الكلمة الخطأ بخلفية ذهبية وخط أحمر تحتها وسهم صغير فوقها، وبقية الآية بلون خفيف. الآية المتروكة كلها. وتبقى مع إعادة رسم الصفحة
let RVM=null;const wk=i=>WL[i]?WL[i][0]+':'+WL[i][1]+':'+WL[i][2]:'';
const mkOf=(tg,k)=>{const i=tg[k],w=WL[i],L=tg.w&&tg.w[k],f=new Set(),o=new Set();if(!L)o.add(wk(i));else L.forEach(m=>{if(m.c===3){const a=WL[m.i];for(let j=ax(a[0],a[1]);WL[j]&&WL[j][0]===a[0]&&WL[j][1]===a[1];j++)f.add(wk(j))}else f.add(wk(m.i))});return{a:w[0]+':'+w[1]+':',f,o}};
const mk1=e=>{const k=e.dataset.k||'',m=RVM;e.classList.toggle('smcf',!!m&&m.f.has(k));e.classList.toggle('smcfo',!!m&&m.o.has(k));e.classList.toggle('smcfa',!!m&&k.indexOf(m.a)===0&&!m.f.has(k))};
const mkAll=()=>document.querySelectorAll(RVM?'.wd':'.wd.smcf,.wd.smcfo,.wd.smcfa').forEach(mk1);
{const _dk=deco;deco=function(r){const v=_dk.apply(this,arguments);if(RVM&&r&&r.querySelectorAll)r.querySelectorAll('.wd').forEach(mk1);return v}}
const flash=(s,a)=>{const l=document.querySelectorAll(`.wd[data-k^="${s}:${a}:"]`);l.forEach(e=>{e.classList.remove('smcf');void e.offsetWidth;e.classList.add('smcf')});setTimeout(()=>l.forEach(e=>e.classList.remove('smcf')),3000)};
const XB=(a,l)=>`<button type="button" class="smcx_" ${a} aria-label="${l}" title="${l}">${ico('M6 6l12 12M18 6L6 18')}</button>`;
// حذف خطأ من جلسة: يُزال من السجل ومن علامات المصحف التي وضعها التسميع
const unm=(L)=>{L.forEach(r=>{const k=r[0]+':'+r[1]+':'+r[2],m=mine[k];if(m&&m.n&&m.n.indexOf(T.t+':')===0)delete mine[k]});LS.s('mine',mine);decoAll()};
const delE=(t,k)=>{const o=HG(),r=o[t];if(!r)return null;const D=(r.e||[]).filter(e=>e[0]+':'+e[1]===k);r.e=(r.e||[]).filter(e=>e[0]+':'+e[1]!==k);r.m=r.e.filter(e=>e[3]!==6).length;HS(o);unm(D);return r};
const twice=(b,f)=>b.onclick=()=>{if(b.dataset.tw)return f();b.dataset.tw=1;const s=b.textContent;b.textContent=T.dq;setTimeout(()=>{if(b.isConnected){delete b.dataset.tw;b.textContent=s}},4000)};
const NE=n=>LN==='ar'?n===1?'خَطَأٌ وَاحِد':n===2?'خَطَآن':AR(n)+(n>10?' خَطَأ':' أَخْطَاء'):AR(n)+' '+T.mn;
function hist(){const h=HL();open_(`<h2>${T.se}</h2>${h.length?`<div class="smcl_">${h.slice(0,60).map((x,i)=>`<div class="smcrw"><button data-hi="${i}"><span>${segs(x).slice(0,2).map(g=>rng(...g)).join('، ')}<br><small>${dt(x.t)}</small></span><small>${NE(x.m||0)}</small></button>${XB(`data-hx="${x.t}"`,T.ds)}</div>`).join('')}</div><button class="b" id="smc-da" style="width:100%">${T.da}</button>`:`<p style="text-align:center">${T.nse}</p>`}<p class="smcn">${T.wh}</p>`);const S=q('sh');S.querySelectorAll('[data-hi]').forEach(b=>b.onclick=()=>{shut();summ(h[+b.dataset.hi],0)});
 S.querySelectorAll('[data-hx]').forEach(b=>b.onclick=()=>{const o=HG(),r=o[b.dataset.hx];delete o[b.dataset.hx];HS(o);r&&unm(r.e||[]);const y=S.scrollTop;hist();S.scrollTop=y});const a=q('smc-da');a&&twice(a,()=>{const L=[];HL().forEach(r=>L.push(...(r.e||[])));Object.keys(mine).forEach(k=>L.push(k.split(':')));HS({});unm(L);hist()})}
// زر الرجوع في الموبايل أثناء التسميع: يسأل «أنهيت الجلسة؟»، و«تم» تعرض الملخص
let skP=0;addEventListener('popstate',()=>{if(skP){skP=0;return}if(X&&!X.fin){open_(`<h2>${T.fq}</h2><button class="b p" id="smc-fd" style="width:100%">${T.fd}</button><button class="b" id="smc-fc" style="width:100%;margin-top:8px">${T.fc}</button>`);q('smc-fd').onclick=()=>{shut();finish()};q('smc-fc').onclick=()=>{shut();try{history.pushState({smc:1},'')}catch(e){}}}else if(RV)rvx()});
// إظهار أخطاء التسميع على المصحف أو إخفاؤها (تبقى محفوظة على الجهاز)
const shM=k=>{const m=mine[k];return m&&(opt().sm||!(m.n&&m.n.indexOf(T.t+':')===0))};
if(!window.khKid&&!window.KDM){const _bg=bgOf;bgOf=function(k){const m=mine[k];if(!m)return _bg(k);delete mine[k];try{return _bg(k)}finally{mine[k]=m}};
 const _d=deco;deco=function(r){_d(r);const pl=document.body.classList.contains('plain');r.querySelectorAll('.wd').forEach(e=>{const m=!pl&&shM(e.dataset.k);e.classList.toggle('mer',!!m);if(m)e.classList.add('k')})}}
// اللمس أثناء التسميع كما هو في المصحف. والكلمة المخفية وحدها لا تفتح التفسير حتى لا تنكشف
// أثناء التسميع: لمسة قصيرة على الصفحة (ولو على كلمة) تخفي شريط التسميع أو تظهره، والضغط المطوّل على الكلمة يفتح قائمتها كما هو
const barOn=()=>document.body.classList.remove('smchb');
addEventListener('click',e=>{if(!X||X.end||!document.body.classList.contains('smc'))return;const t=e.target;if(!t.closest||!t.closest('#book')||t.closest('button,a,input,select,textarea,.m2b,.rb,[role=button],#smcrv')||!q('mn').hidden||document.body.classList.contains('draw')||typeof edit!=='undefined'&&edit)return;
 e.stopImmediatePropagation();e.preventDefault();const h=document.body.classList.toggle('smchb');if(h&&!LS.g('smctb',0)){LS.s('smctb',1);try{toast(T.tb)}catch(x){}}},true);
const _menu=menu;menu=function(ay,k){if(X&&X.hide&&k&&!X.seen.has(WI[k]))return;return _menu.apply(this,arguments)};
addEventListener('keydown',e=>{if(X&&e.key==='Escape'&&!q('sh').classList.contains('on')){e.preventDefault();e.stopPropagation();finish()}},true);
addEventListener('pagehide',()=>{if(X)finish()});document.addEventListener('visibilitychange',()=>{if(document.hidden&&X)finish()});
if(location.hash==='#tasmi')setTimeout(openT,600);window.khTasmi={open:openT,get x(){return X},busy:()=>!!X||!!RV,md:()=>md,mode,sheet,hist,decl:r=>decl(X,WL[Math.max(0,X.cu)][3],r)}})();

// ماذا تُسمِّع: عدد أبيات، أو الباب كاملًا، أو من بيت إلى بيت، أو من الصفحة المفتوحة بلا تحديد
window.khMatn=(()=>{const N=D.cnt[0],C=[5,10,20,30],num=v=>+String(v).replace(/[٠-٩]/g,d=>d.charCodeAt(0)&15).replace(/\D/g,'')||0,cl=n=>Math.max(1,Math.min(N,n)),st=()=>({k:'n',n:10,...LS.g('mtsk',{})}),sv=o=>LS.s('mtsk',{...st(),...o});
const start=r=>{window.MTR=r;shut();anc=null;if(r&&ap['1:'+r[1]]!==cur){go(ap['1:'+r[1]],false);paint()}khTasmi.open()};
let a=1,b=1;const calc=o=>{const i=rubOf(1,a);return o.k==='o'?null:o.k==='n'?[1,a,cl(a+o.n-1)]:o.k==='b'?[1,D.rub[i][1],babE(i)]:[1,a,Math.max(a,b)]};
function ask(at){const o=st(),fp=firstStart(cur)[1],lp=Math.max(...D.pages[cur].flat().map(w=>w[2]));a=at||(o.nx>=fp&&o.nx<=lp?o.nx:fp);b=cl(a+9);if(at&&o.k==='o')sv({k:'n'});draw()}
function draw(){const o=st(),r=calc(o),i=rubOf(1,r?r[1]:a),ch=(k,t,p,x='')=>`<button type="button" class="b" data-k="${k}"${x} aria-pressed="${p}">${t}</button>`;
 open_(`<h2>التَّسْمِيعُ مِنْ حِفْظِك</h2><h3>كَمْ تُسَمِّع؟</h3><div class="row mtc">${C.map(n=>ch('n',byt(n),o.k==='n'&&o.n===n,` data-n="${n}"`)).join('')}${ch('b','الْبَابُ كَامِلًا',o.k==='b')}${ch('r','مِنْ بَيْتٍ إِلَى بَيْت',o.k==='r')}${ch('o','بِلَا تَحْدِيد',o.k==='o')}</div>
 ${o.k==='o'?'<p class="mtp">اقْرَأْ مِنْ أَيِّ بَيْت، وَالْبَرْنَامَجُ يَعْرِفُ مَوْضِعَكَ وَيَمْشِي مَعَك.</p>':`<label class="mtl">الْبَاب<select id="mt-b">${D.rub.map((x,j)=>`<option value="${j}"${j===i?' selected':''}>${AR(j+1)}. ${esc(x[2])}</option>`).join('')}</select></label>${o.k==='b'?'':`<div class="mtr"><label class="mtl">مِنَ الْبَيْت<input id="mt-a" inputmode="numeric" value="${AR(a)}"></label>${o.k==='r'?`<label class="mtl">إِلَى الْبَيْت<input id="mt-z" inputmode="numeric" value="${AR(r[2])}"></label>`:''}</div>`}<p class="mtp">${r[1]===r[2]?'الْبَيْت '+AR(r[1]):`مِنَ الْبَيْت ${AR(r[1])} إِلَى الْبَيْت ${AR(r[2])}`} · ${byt(r[2]-r[1]+1)}</p>`}
 <button type="button" class="b p" id="mt-g">ابْدَأِ التَّسْمِيع</button><div class="row mte"><button type="button" class="b" id="mt-h">جَلَسَاتِي وَأَخْطَائِي</button><button type="button" class="b" id="mt-s">ضَبْطُ التَّسْمِيع</button></div>`);
 const S=$('sh');S.querySelectorAll('.mtc [data-k]').forEach(x=>x.onclick=()=>{sv(x.dataset.n?{k:'n',n:+x.dataset.n}:{k:x.dataset.k});if(x.dataset.k==='r')b=cl(a+9);draw()});
 if($('mt-b'))$('mt-b').onchange=e=>{a=D.rub[+e.target.value][1];b=cl(a+9);draw()};if($('mt-a'))$('mt-a').onchange=e=>{a=cl(num(e.target.value));if(b<a)b=cl(a+9);draw()};if($('mt-z'))$('mt-z').onchange=e=>{b=cl(num(e.target.value));draw()};
 $('mt-g').onclick=()=>{if($('mt-a'))a=cl(num($('mt-a').value));if($('mt-z'))b=cl(num($('mt-z').value));start(calc(st()))};$('mt-h').onclick=()=>{shut();khTasmi.hist()};$('mt-s').onclick=()=>{shut();khTasmi.sheet()}}
// بعد إتمام المقطع يبدأ التسميع التالي مما بعده
const done=()=>{const r=window.MTR;window.MTR=null;if(r&&r[2]<N)sv({nx:r[2]+1})};
return{ask,start,done}})();
if(!document.getElementById('mbd1'))document.body.insertAdjacentHTML('beforeend','<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="mbd1"><feMorphology operator="erode" radius=".28"/></filter><filter id="mbd2"><feMorphology operator="erode" radius=".55"/></filter></svg>');
