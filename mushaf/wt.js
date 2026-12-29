// كلمة كلمة مع القارئ: الكلمة التي ينطقها الآن وحدها تتلوّن بالأخضر، وتنتقل مع صوته. التوقيت من quran-align (المصدر في mushaf/wt/SOURCE.txt)
(()=>{const C={},H=document.documentElement;let on=[],lk='',tm=0,sb='';
const load=k=>C[k]||(C[k]=fetch('mushaf/wt/'+k+'.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(j=>C[k].v=j).catch(()=>{delete C[k]}));
const key=()=>window.KDM?/Husary_Muallim/.test(A.currentSrc||A.src)?'hm':'':RC()[0];
const clear=()=>{on.forEach(e=>e.classList.remove('wn'));on=[];lk=''};
const line=(s,a)=>{const k=key();if(!k||!a)return null;const v=load(k).v||C[k]&&C[k].v,l=v&&v[s-1]&&v[s-1][a-1];if(!l)return null;if(!l.z){let t=0;l.z=l.map(d=>(t+=d)/100)}return l.z};
const mark=(s,a,i)=>{const k=s+':'+a+':'+i;if(k===lk&&on.length&&on[0].isConnected)return;clear();lk=k;on=[...document.querySelectorAll(`.wd[data-k="${k}"]`)];on.forEach(e=>e.classList.add('wn'));
 // الآية الموزعة على صفحتين، أو الصفحة الكبيرة: يتبع الكلمة
 if(document.hidden||window.KDM)return;const e=on.find(e=>e.closest('#book'));if(!e||q0().classList.contains('on'))return;const r=e.getBoundingClientRect();if(!r.width)return;if(wide&&(r.top<60||r.bottom>innerHeight-110))e.scrollIntoView({block:'center',behavior:'smooth'})};
const q0=()=>document.getElementById('sh');
const pageOf=(s,a,i)=>{for(let p=ap[s+':'+a];p<=NP&&p<ap[s+':'+a]+3;p++)if(D.pages[p].some(l=>Array.isArray(l)&&l.some(w=>w[1]===s&&w[2]===a&&w[3]===i)))return p;return 0};
function tick(){if(A.paused||document.hidden||!Q.length)return;const x=Q[qi];if(!x||!x[1]){clear();return}const z=line(x[0],x[1]);H.classList.toggle('wtn',!!z);if(!z){clear();return}
 const g=window.khBg&&khBg.seg,o=g?g.L[g.i][0]:0,t=A.currentTime-o+.06;let i=0;while(i<z.length-1&&z[i+1]<=t)i++;
 const k=x[0]+':'+x[1]+':'+(i+1);if(k!==lk&&!window.KDM&&!on.length&&lk||k!==sb&&!window.KDM){sb=k;const p=pageOf(x[0],x[1],i+1);if(p&&!(two?Math.floor((p-1)/2)===Math.floor((cur-1)/2):p===cur)&&!q0().classList.contains('on')&&p>cur){go(p,true);paint()}}
 mark(x[0],x[1],i+1)}
const run=()=>{clearInterval(tm);if(key())load(key());tm=setInterval(tick,70);tick()},stop_=()=>{clearInterval(tm);if(A.ended||!Q.length){clear();H.classList.remove('wtn')}};
A.addEventListener('play',run);A.addEventListener('pause',stop_);A.addEventListener('ended',()=>setTimeout(()=>{A.paused&&stop_()},300));A.addEventListener('emptied',()=>setTimeout(()=>{if(!Q.length){clear();H.classList.remove('wtn')}},50));
window.khWt={line,tick}})();
