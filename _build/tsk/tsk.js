// تشكيل كلام الواجهة العربي وقت العرض. القاموس (__D__) من _build/tsk/dict.txt، ولا يُعدَّل هذا الملف باليد بل مصدره _build/tsk/tsk.js
// لا يمسّ القرآن ولا المتون ولا أي نص مشكول، ولا بطاقة الترحيب، ولا ما يكتبه المستخدم. والمقطع لا يُشكَّل إلا إذا كان كله في القاموس.
(()=>{if((document.documentElement.lang||'ar').slice(0,2)!=='ar')return;
const DI=/[\u064b-\u0652]/g,T=new Map(),BACK=new Map(),C=new Map();let MX=1;
for(const v of __D__.split('|')){const k=v.replace(DI,'');T.set(k,v);const n=k.split(' ').length;if(n>MX)MX=n}
const RUN=/[\u0621-\u065f\u0670-\u06dd\u06df-\u06e8\u06ea-\u06ed]+(?: +[\u0621-\u065f\u0670-\u06dd\u06df-\u06e8\u06ea-\u06ed]+)*/g,OK=/^[\u0621-\u063a\u0641-\u0652 ]+$/,L=/[\u0621-\u063a\u0641-\u064a]/g;
// أطول عبارة أولًا، ولا بد أن تُغطَّى الكلمات كلها
function seg(r){if(r.endsWith('ـ')){const x=r.slice(0,-1),y=seg(x);return y===x?r:y+'ـ'}if(/ا\u0653/.test(r)){const x=r.replace(/ا\u0653/g,'آ'),y=seg(x);return y===x?r:y}if(!OK.test(r))return r;const d=(r.match(DI)||[]).length;const w=r.replace(DI,'').split(/ +/),N=w.length;if(d&&d>=(N>1?.4:.55)*r.match(L).length)return r;const bad=new Set(),go=i=>{if(i===N)return[];if(bad.has(i))return null;for(let n=Math.min(MX,N-i);n>0;n--){const v=T.get(w.slice(i,i+n).join(' '));if(v){const x=go(i+n);if(x)return[v,...x]}}bad.add(i);return null},o=go(0);return o?o.join(' '):/^أهلًا (?!بك)/.test(r)&&N<4?'أَهْلًا'+r.slice(5):r}
// ما بين القوسين ﴿ ﴾ قرآن لا يُمسّ
// أسماء سور هي أسماء أشخاص أيضًا: تُشكَّل مع رقم الآية وحده
const SN={'محمد':'مُحَمَّد','إبراهيم':'إِبْرَاهِيم','يونس':'يُونُس'};
function tsk(s){if(!s||s.length>6000||!/[\u0621-\u064a]{2}/.test(s))return s;let o=C.get(s);if(o!==undefined)return o;o=s.replace(/^(محمد|إبراهيم|يونس)(?= \d)/,x=>SN[x]).split(/(﴿[^﴾]*﴾?)/).map((x,i)=>i%2?x:x.replace(RUN,seg)).join('');if(C.size>6000)C.clear();C.set(s,o);if(o!==s)BACK.set(o,s);return o}
window.khTsk=tsk;
const NO='.cdov,textarea,input,select[data-raw],script,style,[contenteditable],[data-notsk],.lines,.pg-q';
const ph=e=>{const p=e.getAttribute('placeholder');if(p){const n=tsk(p);if(n!==p)e.setAttribute('placeholder',n)}};
const node=n=>{const s=n.data;if(s.length<2)return;const o=tsk(s);if(o!==s&&n.parentElement&&!n.parentElement.closest(NO))n.data=o};
const walk=e=>{if(e.nodeType===3)return node(e);if(e.nodeType!==1||e.closest('.cdov,script,style,.lines'))return;if(e.hasAttribute('placeholder'))ph(e);for(const x of e.querySelectorAll('[placeholder]'))ph(x);const w=document.createTreeWalker(e,4);let n;const A=[];while(n=w.nextNode())if(n.data.length>1)A.push(n);A.forEach(node)};
const on=()=>(document.documentElement.lang||'ar').slice(0,2)==='ar';
new MutationObserver(M=>{if(!on())return;for(const m of M){if(m.type==='childList')m.addedNodes.forEach(walk);else if(m.type==='characterData')node(m.target);else ph(m.target)}}).observe(document.documentElement,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:['placeholder']});
if(document.body)walk(document.body);
// الكود الذي يقارن نص عنصر بنصه الأصلي يرى الأصل، فلا تتغير وظيفة ولا يدور مراقبان
const td=Object.getOwnPropertyDescriptor(Node.prototype,'textContent');Object.defineProperty(Node.prototype,'textContent',{configurable:true,enumerable:td.enumerable,set:td.set,get(){const v=td.get.call(this);if(!v||v.length>400||this.nodeType!==1)return v;const b=BACK.get(v);return b===undefined?v:b}})})();
