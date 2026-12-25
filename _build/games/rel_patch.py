# الأسئلة الدينية بدرجاتها، وزرّا الحفظ والتعديل. بعد cup_patch.py وride_patch.py، وآمن لو تكرر
import sys,re,os,subprocess
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));subprocess.run([sys.executable,D+'/rel/build.py',S],check=True)
js=open(D+'/rel.js',encoding='utf8').read().strip();P=S+'/kids.html';t=open(P,encoding='utf8').read()
def r(a,b,n=1):
    global t
    if b in t:return
    assert t.count(a)==n,(a,t.count(a));t=t.replace(a,b)
if '/*rel0*/' in t:t=re.sub(r'/\*rel0\*/.*?/\*/rel0\*/',lambda m:js,t,flags=re.S)
else:r('function aend(t){',js+'\nfunction aend(t){')
r("let dbag=[];const dNext=()=>{if(!dbag.length)dbag=shuf(DIN.flatMap(d=>d.q));return dq(dbag.pop())};","const dNext=p=>relQ(p);")
r("const hzMK=async()=>{await bkLd();","const hzMK=async()=>{await rlLd();await bkLd();")
r("function hzR(q,miss){const id=q.id;","function hzR(q,miss){if(q.rl)return rlR(q,miss);const id=q.id;")
# من لا يحفظ إلا قصار السور تدخل له الأسئلة الدينية، ومن اختارها لنفسه
r("function hzQ(ty,su,p,sh){const id=p?p.id:me,k=p?hzK(p):kid(),","function hzQ(ty,su,p,sh){if(ty==='*'&&!su&&!(p&&p.H)&&(g('hzs')==='d'&&(!p||p.id===me)||(p?hzK(p):kid()||{}).hm==='0'&&Math.random()<.65))for(let i=0;i<9;i++){const z=relQ(p);if(!sh||sh(z))return z}const id=p?p.id:me,k=p?hzK(p):kid(),")
r("const q=dOn&&g('tq')==='d'?dNext():hzQ('*',0,S[c]);","const q=dOn&&g('tq')==='d'?dNext(S[c]):hzQ('*',0,S[c]);")
r("[['h',HFZ.h],['s',HFZ.s]]","[['h',HFZ.h],['s',HFZ.s],['d',RLX.s]]")
r("<u>${HFZ.ed}</u></button>","<u class=\"edp\">${RLX.ed}</u></button>")
r('<button class="bt pr" id="hk">${HFZ.go}</button>','<button class="bt pr" id="hk">${RLX.sv}</button>')
r("delete K[i+'|hs'];sv()}nx?nx():go(home)}","delete K[i+'|hs'];sv()}toast(RLX.ok);nx?nx():go(home)}")
c='/*rel1*/.hzb .edp{display:inline-block;padding:3px 18px;border-radius:16px;background:var(--wine);color:#fff;text-decoration:none;font-weight:700}/*/rel1*/'
if '/*rel1*/' in t:t=re.sub(r'/\*rel1\*/.*?/\*/rel1\*/',lambda m:c,t,flags=re.S)
else:i=t.index('</style></head>');t=t[:i]+c+t[i:]
open(P,'w',encoding='utf8').write(t);print('rel ok')
