# تنافس الحفاظ، وتحدي العائلة. بعد extra_patch.py، وآمن لو تكرر
import sys,re,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));js=open(D+'/cup.js',encoding='utf8').read().strip();P=S+'/kids.html';t=open(P,encoding='utf8').read()
CSS='/*cup1*/'+re.sub(r'\n\s*','',open(D+'/cup.css',encoding='utf8').read())+'/*/cup1*/'
if '/*cup0*/' in t:t=re.sub(r'/\*cup0\*/.*?/\*/cup0\*/',lambda m:js,t,flags=re.S);t=re.sub(r'/\*cup1\*/.*?/\*/cup1\*/',lambda m:CSS,t,flags=re.S)
else:
    def r(a,b,n=1):
        global t;assert t.count(a)==n,(a,t.count(a));t=t.replace(a,b)
    r('const TK0=',js+'\naend=(f=>function(...a){f(...a);rdAdd(()=>go(games),{ns:1})})(aend);\nconst TK0=');i=t.index('</style></head>');t=t[:i]+CSS+t[i:]
    B='<button class="cpc" id="cpb"><i>${cupA(2)}</i><span><b>${CX.t}</b><small>${CX.d}</small></span></button>'
    r('R.innerHTML=top(X.team)+`<main class="pad">','R.innerHTML=top(X.team)+`<main class="pad">'+B)
    r('${HFZ.each}</p>`:\'\'}<div class="gg tg">','${HFZ.each}</p>`:\'\'}<div class="gg tg">');r("<small>${X.tm[t][1]}</small></button>`).join('')}</div></main>`;$('#bk').onclick=()=>go(home);","<small>${X.tm[t][1]}</small></button>`).join('')}</div>${famB()}</main>`;$('#bk').onclick=()=>go(home);$('#cpb').onclick=()=>go(cup);")
    r('ok=m=>{SQ.push({q,m});o9(m)}','ok=m=>{SQ.push({q,m});if(!m)famAdd(q.id||me);o9(m)}')
    r("wird:[wird],","wird:[wird],cup:[cup],")
t=t.replace('z:[play,\'z\',0]','z:[zAsk,0]').replace("wlF(k)?go(play,'z',0)",'wlF(k)?go(zAsk,0)').replace("$('#tz').onclick=()=>go(play,'z',sr())","$('#tz').onclick=()=>go(zAsk,sr())");assert t.count('zAsk')>=4
open(P,'w',encoding='utf8').write(t);print('cup ok')
