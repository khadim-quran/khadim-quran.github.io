// زر المتن في الشريط العلوي، وآخر متن فُتح
(()=>{const b=document.createElement('button');b.className='ic';b.id='b-rw';$('b-th').after(b);
b.onclick=()=>{open_(`<h2>اختر المتن</h2><div class="rwl">${Object.keys(RWN).map(r=>`<button type="button" data-r="${r}" aria-pressed="${r===RIW}"><b>${RWN[r][0]}</b><small>${RWN[r][1]}</small></button>`).join('')}</div><p class="sm">الصفحات هي نسخة فضيلة الشيخ مصطفى صقر كما هي. وملاحظاتك وقلمك وموضعك وحفظك محفوظة لكل متن وحده.</p>`);$('sh').querySelectorAll('[data-r]').forEach(x=>x.onclick=()=>x.dataset.r===RIW?shut():location.href=location.pathname+'?m='+x.dataset.r)};
const _p=paint;paint=function(){const r=_p.apply(this,arguments);try{localStorage.setItem('khadim-mushaf-mtn',JSON.stringify({r:RIW,p:cur,t:Date.now()}))}catch(e){}return r}})();
