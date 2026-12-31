// ألوان المتن: الافتراضي القراء ورموزهم بالأحمر والباقي أسود (dN.webp جاهزة)، وألوان نسخة الشيخ كل لون وحده. الأصناف في _build/matn/colors.py
const MCI={durrah:{ink:{1:[178,22,36],2:[48,96,182],4:[178,22,36],5:[74,33,120],6:[178,22,36]},row:[[1,'أَسْمَاءُ الْقُرَّاءِ وَالرُّوَاةِ وَرُمُوزُهُم'],[2,'الْكَلِمَاتُ الْقُرْآنِيَّة'],[4,'عَدَدُ أَبْيَاتِ الْبَابِ بِجِوَارِ عُنْوَانِه'],[5,'خَاتِمَةُ الْمَنْظُومَة']],w:[4,5]},
 shatibiyyah:{ink:{1:[0,174,239],2:[236,0,140],3:[255,242,0],4:[236,0,140],6:[236,0,140]},to:{3:[150,104,16]},row:[[1,'أَسْمَاءُ الْقُرَّاءِ وَالرُّوَاةِ وَرُمُوزُهُم'],[2,'الْكَلِمَاتُ الْقُرْآنِيَّة'],[3,'عَنَاوِينُ الْأَبْوَاب'],[4,'عَدَدُ أَبْيَاتِ الْبَابِ بِجِوَارِ عُنْوَانِه']],w:[3,4]}}[RIW]||null;
let MCS=(()=>{let v=null;try{v=JSON.parse(localStorage.getItem(LP('mcol')))}catch(e){}return v&&Array.isArray(v.c)?v:{r:1,c:[]}})();
const mcAll=()=>MCI&&MCI.row.every(x=>MCS.c.includes(x[0])),mcDef=()=>MCS.r&&!MCS.c.length,mcU=n=>`matn/${RIW}/${n}.webp`,mcL=async s=>{const i=new Image();i.src=s;await i.decode();return i};
const mcD=(i,w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0,w,h);return[c,x,x.getImageData(0,0,w,h)]};
// يركّب الصفحة: أساسها الافتراضية، وكل لون مُشغَّل تؤخذ نقاطه من صورة الشيخ نفسها
async function mcMix(o,d,p){const[a,b,k]=await Promise.all([mcL(mcU(o+p)),mcL(mcU(d+p)),mcL(mcU('c'+p))]),w=a.naturalWidth,h=a.naturalHeight,A=mcD(a,w,h)[2].data,[cv,cx,B]=mcD(b,w,h),K=mcD(k,w,h)[2].data,O=B.data;
 for(let i=0;i<O.length;i+=4){const q=Math.round(K[i]/40);if(!q)continue;const on=q===6?mcAll():MCS.c.includes(q),t=on?MCI.to&&MCI.to[q]:q===1&&!MCS.r?[24,20,20]:0;if(!on&&!t)continue;
  if(!t){O[i]=A[i];O[i+1]=A[i+1];O[i+2]=A[i+2];continue}const I=MCI.ink[q],x=255-I[0],y=255-I[1],z=255-I[2],m=Math.max(0,Math.min(1,((255-A[i])*x+(255-A[i+1])*y+(255-A[i+2])*z)/(x*x+y*y+z*z)));O[i]=255-m*(255-t[0]);O[i+1]=255-m*(255-t[1]);O[i+2]=255-m*(255-t[2])}
 cx.putImageData(B,0,0);const bl=await new Promise(r=>cv.toBlob(r,'image/webp',.92));return URL.createObjectURL(bl)}
// صورة الصفحة، وصورتها بلا كلمات للتسميع
async function mcSrc(p){const n=[mcU('d'+p),mcU('db'+p)];if(!MCI)return MCS.r?n:[mcU(p),n[1]];if(mcDef())return n;if(mcAll()&&!MCI.to)return[mcU(p),mcU('b'+p)];
 return[await mcMix('','d',p),MCS.c.some(x=>MCI.w.includes(x))?await mcMix('b','db',p):n[1]]}
