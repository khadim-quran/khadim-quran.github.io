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
