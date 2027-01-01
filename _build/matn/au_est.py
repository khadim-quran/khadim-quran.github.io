# توقيت الأبيات التقريبي لصوت د. أيمن سويد: بداية كل باب من فصول الفيديو (matn/ays.json)، والأبيات داخله بنسبة عدد حروفها (معدل الثانية لكل حرف محسوب من الأبواب كلها).
# الاستعمال: python3 _build/matn/au_est.py durrah shatibiyyah jazariyyah  → /tmp/<m>-tm.json ثم يُنسخ إلى matn/ مع حقل src. التوقيت الدقيق يحل محله من timing.html
import json,re,sys
import os
R=os.path.dirname(os.path.abspath(__file__))+'/../../'
A=json.load(open(R+'matn/ays.json'))
END={'durrah':2628}
AR=re.compile('[\u0621-\u064A]')
def est(m):
    d=json.load(open(R+f'matn/{m}.json'));T=A[m]['t']
    L={}
    for pg in d['p']:
        for ln in pg:
            if not isinstance(ln,list):continue
            for w in ln:
                if isinstance(w,list) and len(w)>=3 and isinstance(w[1],int):
                    w=[w[0],0,w[1]]
                    L[w[2]]=L.get(w[2],0)+len(AR.findall(re.sub(r'\d','',str(w[0]))))
    n=max(L);starts=[r[1] for r in d['rub']]
    assert len(starts)==len(T),(len(starts),len(T))
    babs=[list(range(starts[i],(starts[i+1] if i+1<len(starts) else n+1))) for i in range(len(starts))]
    # fit window = a*letters + b*count over babs 2..N-1 (least squares, 2 params)
    import itertools
    X=[];Y=[]
    for i in range(1,len(babs)-1):
        X.append((sum(L[b] for b in babs[i]),len(babs[i])));Y.append(T[i+1]-T[i])
    sxx=sum(x*x for x,_ in X);sxy=sum(x*y for x,y in X);syy=sum(y*y for _,y in X)
    sx1=sum(x*t for (x,_),t in zip(X,Y));sy1=sum(y*t for (_,y),t in zip(X,Y))
    det=sxx*syy-sxy*sxy;a=(sx1*syy-sxy*sy1)/det;b=(sxx*sy1-sxy*sx1)/det
    if a<=0 or b<0: a=sum(Y)/sum(x for x,_ in X);b=0
    out={};res=[]
    # آخر فصل في الفيديو قصير جدًا وما قبله طويل جدًا: الخاتمة داخلة في الفصل قبل الأخير والفصل الأخير ختام. ندمج البابين في نافذة واحدة تنتهي عند بداية الفصل الأخير
    fix=None
    e2=sum(a*L[x]+b for x in babs[-2]);e1=sum(a*L[x]+b for x in babs[-1])
    if (T[-1]-T[-2])>1.6*e2 and m in END and (END[m]-T[-1])<0.6*e1: fix='end'
    if (T[-1]-T[-2])>1.6*e2 and m not in END: fix='end';END[m]=A[m]['t'][-1]+99
    if fix:
        babs=babs[:-2]+[babs[-2]+babs[-1]];T=T[:-1]
        if fix=='end': END[m]=A[m]['t'][-1]
    for i,bb in enumerate(babs):
        exp=sum(a*L[x]+b for x in bb)
        s=T[i];e=T[i+1] if i+1<len(T) else END.get(m,s+exp+1.5)
        win=e-s;ex=win-exp
        lead=ex if i==0 else min(max(ex*0.4,0.3),6)
        lead=max(0.3,min(lead,win*0.5))
        k=(win-lead)/exp if exp else 1
        t=s+lead
        for x in bb:
            out[x]=round(max(s,t-0.4),1);t+=(a*L[x]+b)*k
        res.append((i+1,len(bb),round(win,1),round(exp,1),round(k,2)))
    return out,a,b,res,n,fix
for m in sys.argv[1:]:
    o,a,b,res,n,fix=est(m);print(' fix',fix)
    print(m,'a=%.3f s/letter b=%.2f s/bayt'%(a,b),'bayts',n,len(o))
    print(' k range',min(r[4] for r in res[1:-1]),max(r[4] for r in res[1:-1]))
    print(' worst',sorted(res[1:-1],key=lambda r:abs(r[4]-1))[-5:])
    json.dump({'m':m,'v':A[m]['v'],'approx':1,'t':{str(k):v for k,v in sorted(o.items())}},open(f'/tmp/{m}-tm.json','w'),ensure_ascii=False)
