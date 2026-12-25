/*rel0*/// ==== الأسئلة الدينية: 4 درجات. الطفل يبدأ من الأسهل، والكبير من الأولى، ثم ترتفع أو تنخفض بإجاباته. الأدلة في _build/games/rel/items.txt
let RLB=null;const RLX={ar:{s:'أسئلة دينية',r:'المصدر',sv:'حفظ',ok:'تم الحفظ',ed:'تعديل'},en:{s:'Islamic knowledge',r:'Source',sv:'Save',ok:'Saved',ed:'Edit'},ur:{s:'دینی سوالات',r:'ماخذ',sv:'محفوظ کریں',ok:'محفوظ ہو گیا',ed:'ترمیم'}}[LG];
const rlLd=async()=>{if(!RLB)try{RLB=await jget(`kids/rel-${LG}.json`)}catch(e){RLB={q:[]}}};
const rlKid=()=>[...DIN,...STO].flatMap(d=>d.q),rlLv=id=>{const v=K[id+'|rl'];return v===undefined?ADL((K['k:'+id]||{}).w)?1:0:v};
function relQ(p,lv){const id=p&&p.id||me,B=RLB&&RLB.q||[],C=rlKid(),L=lv===undefined?rlLv(id):lv,seen=K[id+'|rs']||[],mis=(K[id+'|rm']||[]).filter(x=>x[0]==='k'?C[+x.slice(1)]:B[+x.slice(1)]);
 const ks=C.map((_,i)=>'k'+i),bs=v=>B.map((q,i)=>q.v===v?'b'+i:0).filter(Boolean),r=Math.random();let P=L<1||!B.length?ks:L===1?r<.2?ks:bs(1):r<.75?bs(L):bs(L-1),F=P.filter(x=>!seen.includes(x));if(!F.length)F=P;
 const x=lv===undefined&&mis.length&&Math.random()<.2&&!seen.slice(-4).includes(mis[0])?mis[0]:pick(F);K[id+'|rs']=seen.concat(x).slice(-45);const b=x[0]==='b'?B[+x.slice(1)]:0,z=dq(b?b.q:C[+x.slice(1)]);z.id=id;z.rl=x;if(b){const s=b.r||RLB.f.replace('{}',sn(b.s)).replace('{}',N(b.a));z.nt=z.nx=`${RLX.r}: ${s}`}return z}
// 3 إجابات صحيحة متتالية ترفع الدرجة، وغلطتان متتاليتان تخفضانها، وما أخطأ فيه يعود إليه
function rlR(q,miss){const id=q.id;if(!id||!K['k:'+id])return;let c=K[id+'|rc']||0,L=rlLv(id);c=miss?Math.min(0,c)-1:Math.max(0,c)+1;if(c>=3){L=Math.min(3,L+1);c=0}if(c<=-2){L=Math.max(ADL(K['k:'+id].w)?1:0,L-1);c=0}K[id+'|rc']=c;K[id+'|rl']=L;const M=(K[id+'|rm']||[]).filter(x=>x!==q.rl);if(miss)M.push(q.rl);K[id+'|rm']=M.slice(-20);sv()}/*/rel0*/
