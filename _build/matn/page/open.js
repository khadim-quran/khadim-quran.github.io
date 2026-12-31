// صفحة الافتتاح: يمين أول صفحتين على الشاشة العريضة، فتبدأ الصفحة الأولى من الشمال كالكتاب المطبوع
(()=>{const o=document.createElement('div');o.className='slot r mop';o.style.order=-1;if(NP%2===0){const e=document.createElement('div');e.className='slot l mop';book.append(e)}book.append(o); // الصفحة الأخيرة اليمنى يقابلها فراغ
const fill=()=>{const g=two&&book.children[0].querySelector('.page');if(!g){if(!two)o.replaceChildren();return}if(o.firstChild&&o.dataset.v===String(ver))return;o.dataset.v=ver;const c=g.cloneNode(false),b=g.clientHeight;c.innerHTML=`<div class="mopn" style="font-size:${g.clientWidth/21}px"><i>\ufb51\ufb52\ufb53</i><b>مَتْن ${MNM}</b><span>${RWN[RIW][1]}</span></div>`;o.replaceChildren(c)};
new MutationObserver(fill).observe(book.children[0],{childList:true});addEventListener('resize',()=>setTimeout(fill,400));fill();
if(two)go(cur,false)})();
