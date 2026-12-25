# تنويع الأسئلة، وبنك «أسئلتي» في الألعاب، والنتيجة وإعادة الأخطاء. بعد wird_patch.py، وآمن لو تكرر
import sys,re,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));js=open(D+'/extra.js',encoding='utf8').read().strip();P=S+'/kids.html';t=open(P,encoding='utf8').read()
CSS='/*extra1*/.rdx{display:grid;justify-items:center;gap:12px;width:100%}.rds{margin:0;font-size:23px}.rds b{font-size:30px;color:var(--teal);unicode-bidi:isolate}.rdl{width:100%;padding:8px 14px;border-radius:22px;background:#fff;box-shadow:0 4px 0 var(--line);text-align:start}.rdl summary{min-height:44px;display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:700;cursor:pointer}.rdl>div{padding:12px 0;border-top:2px solid var(--line)}.rdl p{margin:0 0 6px;font-size:18px;line-height:1.7}.rdl .qv{font-size:22px;line-height:2;padding:6px 10px}.rdl .rdn{font-size:17px;opacity:.85}.rxm{display:grid;grid-template-columns:1fr 1fr;gap:10px}.rxm>div{display:grid;gap:10px;grid-auto-rows:1fr}.ld .es{flex-wrap:wrap;justify-content:center;max-width:100%}.rxm button{min-height:74px;padding:4px 8px;border:3px solid var(--line);border-radius:20px;background:#fff;font-size:19.5px;line-height:1.6;overflow-wrap:anywhere}.rxm button.on{border-color:var(--teal);background:#e6f6f2}.rxm .ys,.rxo .ys{color:#1c4a33;opacity:1}.rxm .p1{background:#d8f0dc;border-color:#58a86c}.rxm .p2{background:#dcebfa;border-color:#5a93c9}.rxm .p3{background:#fdebc8;border-color:#d9a33c}.rxm .p4{background:#efe2f8;border-color:#9a74c4}.rxm button.no,.rxo button.no{animation:rxn .35s}@keyframes rxn{25%{transform:translateX(-7px)}75%{transform:translateX(7px)}}.rxo.opts{grid-template-columns:1fr}.rxm b{font-size:21px}.rxo button{position:relative;padding-inline-start:46px}.rxo em{position:absolute;inset-inline-start:10px;top:50%;translate:0 -50%;width:30px;height:30px;border-radius:50%;border:2px dashed #c9a24a;font-style:normal;font-size:17px;line-height:26px;text-align:center}.rxo .ys em{border-style:solid;background:#2b7a50;color:#fff}.rxs{margin:14px auto;display:flex}.rxc{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:14px 0}/*/extra1*/'
if '/*extra0*/' in t:t=re.sub(r'/\*extra0\*/.*?/\*/extra0\*/',lambda m:js,t,flags=re.S);t=re.sub(r'/\*extra1\*/.*?/\*/extra1\*/',lambda m:CSS,t,flags=re.S)
else:
    def r(a,b,n=1):
        global t;assert t.count(a)==n,(a,t.count(a));t=t.replace(a,b)
    m=re.search(r"const HTY=\[.*?\];",t);assert m;t=t[:m.end()]+'\n'+js+'\n'+t[m.end():]
    i=t.index('</style></head>');t=t[:i]+CSS+t[i:]
    r('const hzMK=async()=>{if(MK)return;','const hzMK=async()=>{await bkLd();if(MK)return;')
    r("z.t='h'+y;z.hk=[y,q,a];z.id=id}return z};","z.t='h'+y;z.hk=z.hk||[y,q,a];z.id=id}return z};")
    r('go=(f,...a)=>{nav++;','go=(f,...a)=>{nav++;SQ=[];')
    r('function qbody(q,el,ok,who){','function qbody(q,el,ok,who){{const o9=ok;ok=m=>{SQ.push({q,m});o9(m)}}if(q.rx)return rxB(q,el,ok,who);')
    r('${q.pl?esc(o):Q(o)}</button>`).join','${q.bk?bkT(o):q.pl?esc(o):Q(o)}</button>`).join',2)
    r("if(q.pl&&q.qq){rdQ(q,el)","if(q.pl&&q.qq&&!q.bk){rdQ(q,el)")
    r('<small>${HFZ.zd}</small></button>','<small>${HFZ.zd}</small></button>${rvB()}');r("$('#tz').onclick=()=>go(play,'z',sr());","$('#tz').onclick=()=>go(play,'z',sr());if($('#tv'))$('#tv').onclick=()=>go(redoOld);")
    # النتيجة وإعادة الأخطاء في آخر كل شاشة نهاية
    r('go(sto);party(1,3500);praise()','go(sto);rdAdd(()=>go(sto));party(1,3500);praise()')
    r('const TK0=',"end=(f=>function(...a){f(...a);rdAdd(()=>go(games))})(end);dend=(f=>function(...a){f(...a);rdAdd(()=>go(din),{ns:1})})(dend);tend=(f=>function(...a){f(...a);rdAdd(()=>go(team),{ns:1,tm:1})})(tend);wirdE=(f=>function(...a){f(...a);rdAdd(()=>go(wird))})(wirdE);\nconst TK0=")
# الأسئلة التي يحكم فيها اللاعب على نفسه لا تدخل المنافسات
if '/*nocard*/' not in t:
    a="if(ty==='*'&&HR.slice(-3)";assert t.count(a)==1;t=t.replace(a,"if(y==='c'&&p&&!p.H)continue;/*nocard*/"+a)
open(P,'w',encoding='utf8').write(t);print('extra ok')
