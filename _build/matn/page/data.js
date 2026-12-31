// مصحف المتن: نفس المصحف بكل أدواته، وصفحاته صور نسخة الشيخ كما هي (وطيبة النشر من نص دار الإسلام بتنسيقنا، _build/matn/tayyibah)، والبيت مكان الآية، والباب مكان الربع
const RWN={durrah:['الدُّرَّةُ الْمُضِيَّة','لِلْإِمَامِ ابْنِ الْجَزَرِيّ · تَحْتَ الْمُرَاجَعَة'],shatibiyyah:['الشَّاطِبِيَّة','حِرْزُ الْأَمَانِي، لِلْإِمَامِ الشَّاطِبِيّ · تَحْتَ الْمُرَاجَعَة'],tayyibah:['طَيِّبَةُ النَّشْر','لِلْإِمَامِ ابْنِ الْجَزَرِيّ · تَحْتَ الْمُرَاجَعَة']},RNM='';
const RIW=(()=>{const K='khadim-mushaf-mtn';let s={};try{s=JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(e){}const q=new URLSearchParams(location.search),m=q.get('m'),R=RWN[m]?m:RWN[s.r]?s.r:'durrah';if(m){q.delete('m');const x=q.toString();history.replaceState(null,'',location.pathname+(x?'?'+x:'')+location.hash)}
 try{const k='khadim-mushaf-'+R+'~page';if(localStorage.getItem(k)===null)localStorage.setItem(k,'1');localStorage.setItem(K,JSON.stringify({r:R,p:+localStorage.getItem(k)||1,t:s.t||0}))}catch(e){}return R})();
const MNM=RWN[RIW][0],LP=k=>'khadim-mushaf-'+(/^(page|trk|rubd|ink|hl|ul|mine|notes|hand|voice|smch|qsr|mtsk|mcol|where-..)$/.test(k)?RIW+'~':'')+k;
document.title=MNM+' · خَادِمُ الْقُرْآنِ الْكَرِيم';
/*mcol*/
let RD=null;window.MTR=null;const RWF=(async()=>{const f=new FontFace('RW','url(fonts/scheherazade-400.woff2)');await f.load();document.fonts.add(f)})();
function rwData(D){RD=D;const N=D.c[0];return{pages:D.p.map(p=>p.map(l=>l.map(([t,n,i])=>{const z=t.split('\u00a0');return[z[0],1,n,i,z[1]||'']}))),mk:{},marks:[],rub:D.rub,cnt:D.c,q:{},sp:{1:1},names:['الْبَيْت']}}
const rwFit=()=>{},PRV=1,PRC={};
// اسم الباب بترتيبه، ومداه من الأبيات
const babN=i=>D.rub[i][2],babE=i=>D.rub[i+1]?D.rub[i+1][1]-1:D.cnt[0],babR=i=>D.rub[i][1]===babE(i)?'الْبَيْت '+AR(babE(i)):'الْأَبْيَات '+AR(D.rub[i][1])+' – '+AR(babE(i)),babV=i=>babE(i)-D.rub[i][1]+1,byt=n=>n===1?'بَيْتٌ وَاحِد':n===2?'بَيْتَان':n<11?n+' أَبْيَات':n+' بيتًا';
const MU0=300; // عرض الصفحة بوحدات الرسم
function prP(p){return PRC[p]||(PRC[p]=(async()=>{const g=RD.g[p-1],u=MU0/g.c[0],[S,SB]=await mcSrc(p);await mcL(S);return{S,SB,v:[0,0],c:[0,0,MU0,g.c[1]*u],h:80*u,l:g.l.map(x=>x*u),g,u}})().catch(e=>{delete PRC[p];throw e}))}
function prH(p,G,sc){const g=G.g,k=G.u*sc,L=g.l,E=(l,r)=>`left:${(l*k).toFixed(1)}px;width:${((r-l)*k).toFixed(1)}px`,top=i=>Math.max(0,L[i]-(i&&L[i]-L[i-1]<150?100:84),i?L[i-1]+30:0),bot=i=>L[i+1]&&top(i+1)<L[i]+48?top(i+1):L[i]+48;
 return`<img class="prn mim" src="${G.S}" alt="" draggable="false" style="left:0;top:0;width:${g.c[0]*k}px;height:${g.c[1]*k}px"><img class="prn mim mib" data-b="${G.SB}" alt="" draggable="false" style="left:0;top:0;width:${g.c[0]*k}px;height:${g.c[1]*k}px">`+D.pages[p].map((l,i)=>{const t=top(i),h=bot(i)-t,X=g.w[i],n=g.n[i],x0=j=>X[j][0]-(j===l.length-1?14:0);
 return`<div class="ln" style="top:${(t*k).toFixed(1)}px;height:${(h*k).toFixed(1)}px;--im:url(${G.S});--iw:${(g.c[0]*k).toFixed(1)}px;--iy:${(-t*k).toFixed(1)}px">`+l.map((w,j)=>`<span class="wd" data-k="1:${w[2]}:${w[3]}" data-a="1:${w[2]}" style="${E(x0(j),X[j][1]+(j||n?0:14))};--ix:${(-x0(j)*k).toFixed(1)}px">${w[0]}</span>`).join('')+(n?`<span class="an" data-a="1:${l[0][2]}" style="${E(n[0],n[1])}">${A0(l[0][2])}</span>`:'')+'</div>'}).join('')}
