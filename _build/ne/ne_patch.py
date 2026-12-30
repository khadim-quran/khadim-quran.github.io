#!/usr/bin/env python3
"""النسخة النيبالية (المرحلة الأولى): صفحة ne.html مستقلة وخفيفة، وربطها بأدوات البرنامج واللغات. آخر خطوة في finish.sh.  python3 _build/ne/ne_patch.py .
النصوص كلها في ne.json (العربي ثم النيبالي)، والسور في suras.json من فهرس طبعة المجمع. آمن التكرار."""
import json,re,sys,os,hashlib,glob
S=sys.argv[1] if len(sys.argv)>1 else '.';D=os.path.dirname(os.path.abspath(__file__))
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,t):
    if not os.path.exists(p) or rd(p)!=t:open(p,'w',encoding='utf-8').write(t)
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
W=json.loads(rd(D+'/ne.json'));Q=json.loads(rd(D+'/suras.json'));X=json.loads(rd(S+'/kids/text.json'))
assert len(X)==114 and sum(map(len,X))==6236 and len(Q['n'])==len(Q['a'])==len(Q['p'])==114
P={k:v[1] for k,v in W['page'].items()}
def once(t,a,b,n=1,f=''):
    if b in t:return t
    assert t.count(a)>=1,(f,'مش موجود',a[:70]);return t.replace(a,b) if n==0 else t.replace(a,b,n)
# 1) أداة الصلاة والقبلة والسبحة
f=S+'/tools/tools.js';t=rd(f)
t=re.sub(r'/\*ne\*/.*?/\*ne/\*/','',t,flags=re.S)
o={k:v for k,v in W['tools'].items() if k!='tm'};m=re.search(r'done:("[^"]+")\}\}\[nt\]\|\|\{\}',t);o['done']=json.loads(m[1])
t=t.replace(m[0],'done:'+m[1]+'}/*ne*/,ne:'+J(o)+'/*ne/*/}[nt]||{}',1)
i=t.index(',te=[[')
i=t.index('}]],',i)+3
t=t[:i]+'/*ne*/.map((x,i)=>(x[1].ne='+J(W['tools']['tm'])+'[i],x))/*ne/*/'+t[i:]
t=once(t,'id:"id-ID"}[nt]','id:"id-ID",ne:"ne-NP-u-nu-latn"}[nt]')
t=once(t,'nt==="en"?` ${n}M`','nt==="en"||nt==="ne"?` ${n}M`')
t=once(t,'s=new Date().toLocaleDateString(Qt+"-u-ca-islamic','s=nt==="ne"?((d,q)=>q.format(d).replace(/^(\\d+)\\D+(\\d+)\\D+(\\d+).*$/,(_,a,b,c)=>b+" "+u.hm[a-1]+" "+c+" हिजरी"))(new Date,new Intl.DateTimeFormat("en-u-ca-islamic-umalqura-nu-latn",{day:"numeric",month:"numeric",year:"numeric"})):new Date().toLocaleDateString(Qt+"-u-ca-islamic')
t=once(t,'${new Date().toLocaleDateString(Qt,{weekday:"long",day:"numeric",month:"long"})}','${nt==="ne"?(d=>u.wd[d.getDay()]+", "+d.getDate()+" "+u.mo[d.getMonth()])(new Date):new Date().toLocaleDateString(Qt,{weekday:"long",day:"numeric",month:"long"})}')
t=once(t,'[et||E?"ش":"N",et?"ق":E?"مش":"E",et||E?"ج":"S",et?"غ":E?"مغ":"W"]','(nt==="ne"?["उ","पू","द","प"]:[et||E?"ش":"N",et?"ق":E?"مش":"E",et||E?"ج":"S",et?"غ":E?"مغ":"W"])')
t=t.replace('Karachi|Kolkata|Calcutta|Dhaka|Kabul/','Karachi|Kolkata|Calcutta|Dhaka|Kabul|Kathmandu|Katmandu/').replace('Karachi|Kolkata|Dhaka|Kabul|Istanbul/','Karachi|Kolkata|Dhaka|Kabul|Kathmandu|Katmandu|Istanbul/')
wr(f,t);TV=hashlib.md5(t.encode()).hexdigest()[:8]
# 2) الصفحة، والسور، وملف التثبيت
os.makedirs(S+'/ne/q',exist_ok=True)
for i,v in enumerate(X):wr(f'{S}/ne/q/{i+1}.json',J(v))
NW=[]   # المسلم الجديد (new.json): q آية من نص المصحف (سورة، آية، المعنى، من كلمة، إلى كلمة)، s خطوة، p نص، h عنوان، z ذكر ونطقه ومعناه، f آية من الفاتحة، l رابط درس
for l in json.loads(rd(D+'/new.json')):
    o=[]
    for x in l['d']:
        if x[0]=='q':w=X[x[1]-1][x[2]-1].split();o.append(['q',' '.join(w[slice(*x[4:6])] if len(x)>4 else w),x[3],x[1],x[2]])
        elif x[0]=='f':o.append(['f',X[0][x[1]-1],x[2],x[1]])
        else:o.append(x)
    NW.append([l['t'],o])
h=rd(D+'/page.html');h=re.sub(r'\{\{(\w+)\}\}',lambda m:P[m[1]],h)
for k,v in [('T',P),('SN',Q['n']),('AN',Q['a']),('AC',[len(x) for x in X]),('PG',Q['p']),('NW',NW)]:h=re.sub(r'/\*'+k+r'\*/(\{\}|\[\])',lambda m:J(v),h)
h=h.replace("/*BM*/''",J(X[0][0])).replace('/*TV*/',TV);assert '/*T' not in h and '{{' not in h
wr(S+'/ne.html',h)
M=json.loads(rd(S+'/manifest-id.webmanifest'));M.update(name=P['name'],short_name=P['name'],description=P['desc'],lang='ne',start_url='https://khadimquran.com/ne.html',id='khadim-quran-ne')
M['shortcuts']=[{'name':P['quran'],'url':'ne.html#q'}];M.pop('screenshots',None)
wr(S+'/manifest-ne.webmanifest',json.dumps(M,ensure_ascii=False,indent=1)+'\n')
# 3) قارئ الكتب والقلم
B=W['book'];js=lambda o:'{'+','.join(k+':'+json.dumps(v,ensure_ascii=False) for k,v in o.items())+'}'
f=S+'/book.html';t=rd(f)
t=re.sub(r'/\*ne\*/.*?/\*ne/\*/','',t,flags=re.S)
t=once(t,"['ar','en','fr','id','ur'].includes(LG)","['ar','en','fr','id','ur','ne'].includes(LG)")
t=t.replace('const T={ar:{b:','const T={/*ne*/ne:'+js(B)+',/*ne/*/ar:{b:',1)
t=t.replace('const IN={"ar"','const IN={/*ne*/"ne":'+J(W['bookIn'])+',/*ne/*/"ar"',1)
t=once(t,"ur:'ur.html'}[LG],MU='mushaf'+(LG==='ar'?'':'-'+LG)+'.html'","ur:'ur.html',ne:'ne.html'}[LG],MU=LG==='ne'?'ne.html#q':'mushaf'+(LG==='ar'?'':'-'+LG)+'.html'")
t=once(t,'<a href="${HM}#lib">${iv(J.lib)}${T.lib}</a><a href="${HM}#test">${iv(J.tst)}${T.tst}</a>','${LG==="ne"?"":`<a href="${HM}#lib">${iv(J.lib)}${T.lib}</a><a href="${HM}#test">${iv(J.tst)}${T.tst}</a>`}')
t=once(t,"ur:'ترجمہ'}[LG]","ur:'ترجمہ',ne:'"+W['bookM']['tr']+"'}[LG]")
t=t.replace('${M.nl?`','${M.nl&&LG!=="ne"?`').replace('${M.en?`','${M.en&&LG!=="ne"?`')
assert '/*ne*/ne:' in t and '/*ne*/"ne"' in t
wr(f,t)
f=S+'/tools/ink.js';t=rd(f);t=re.sub(r'/\*ne\*/.*?/\*ne/\*/','',t,flags=re.S)
t=t.replace("X={\nar:{","X={/*ne*/ne:"+js(W['ink'])+",/*ne/*/\nar:{",1);assert '/*ne*/ne:' in t
for k,v in W['inkM'].items():t=re.sub(r"(\b"+k+r":\{en:'[^}]*?)(,ne:'[^']*')?\}",lambda m:m[1]+",ne:'"+v+"'}",t,count=1)
wr(f,t)
f=S+'/books/list.json';L=json.loads(rd(f))
for k in 'thae':L['nepali-quran'][k]['ne']=W['bookM'][k]
wr(f,J(L))
# 4) «नेपाली» في اختيار اللغة في كل الصفحات
for f in sorted(glob.glob(S+'/*.html')):
    if os.path.basename(f) in('ne.html','book.html','privacy.html','kids.html'):continue
    a=t=rd(f)
    t=re.sub(r'(P=\{"ar":"[\w-]+\.html"[^}]*?"ur":"[\w-]+\.html")\}',r'\1,"ne":"ne.html"}',t)
    t=re.sub(r"((?:const |,)N=\{ar:'العربية'[^}]*?ur:'اردو')\}",r"\1,ne:'नेपाली'}",t)
    t=re.sub(r"(\['ur','[\w-]+\.html','اردو'\])\]",r"\1,['ne','ne.html','नेपाली']]",t)
    t=re.sub(r"(\['ur\.html','اردو'\])\]",r"\1,['ne.html','नेपाली']]",t)
    if os.path.basename(f) in('index.html','en.html','ur.html','fr.html','id.html') and 'hreflang="ne"' not in t:
        t=re.sub(r'(<link rel="alternate" hreflang="id"[^>]*>)',r'\1<link rel="alternate" hreflang="ne" href="https://khadimquran.com/ne.html">',t,count=1)
    if t!=a:wr(f,t)
# 5) الخصوصية
f=S+'/privacy.html';t=rd(f);t=re.sub(r'<!--ne-->.*?<!--/ne-->','',t,flags=re.S);V=[x[1] for x in W['privacy']]
t=t.replace('</nav>','<!--ne--><a href="#ne" lang="ne">नेपाली</a><!--/ne--></nav>',1)
t=t.replace('</section></main>',f'</section><!--ne--><section id="ne" lang="ne" dir="ltr"><h1>{V[0]}</h1>'+''.join(f'<p>{x}</p>' for x in V[1:-1])+f'<a class="b" href="ne.html">{V[-1]}</a></section><!--/ne--></main>',1)
assert t.count('<!--ne-->')==2;wr(f,t);print('النيبالية: ne.html',len(h)//1024,'KB')
