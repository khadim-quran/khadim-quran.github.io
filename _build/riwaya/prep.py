# تجهيز بيانات الخلاف على ملفات الشيخ مصطفى، ثم خريطة الحبر. python3 prep.py <مجلد الموقع>
import json,re,sys,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import inkmap as I
S=sys.argv[1];R=S+'/riwayat/'
MK='\u064b-\u065f\u0670\u06d6-\u06ed'
def fix(r):
    K=json.load(open(R+f'kh-{r}.json'));n=0
    def ent(a,test,new,types):
        nonlocal n
        for x in K.get(a,[]):
            if test(re.sub('[{}a-z]','',x[3])):
                if x[3]!=new(x[3]): x[3]=new(x[3]);x[1]=''.join(dict.fromkeys(types+x[1]));n+=1
                return
        print('!! لم يوجد',r,a)
    for a in K:
        for x in K[a]:
            if r=='warsh': x[3]=x[3]  # المدود القديمة القليلة تأخذها طبقة المد
            if r=='warsh':
                x[3]=re.sub(r'\{([a-z]*)m([a-z]*)([^}]*)\}',lambda m:'{'+m[1]+m[2]+m[3]+'}' if m[1]+m[2] else m[3],x[3]);x[1]=x[1].replace('m','') or x[1]
            if r=='warsh':
                x[3]=x[3].replace('{hا}{bٰ}','{bhاٰ}')
                y=re.sub('\\{([a-z]*)b([a-z]*)(?=[يےو]ْ)',r'{\1e\2',x[3])
                if y!=x[3]: x[3]=y;x[1]=(x[1].replace('b','') if '{b' not in y else x[1])+'e'
            # الإمالة والتقليل: الحرف والألف بعده، كما في ملفات الشيخ
            x[3]=re.sub(r'\{([a-z]*i[a-z]*)([^}]*)\}(ىٰ|يٰ|ٰ|ا|ى|ي(?=ٰ))',r'{\1\2\3}',x[3])
    if r=='warsh':
        ent('6:125',lambda t:t.startswith('نُوت۪'),lambda m:'نُ{hو}{iت۪ىٰ}','i')
        ent('9:8',lambda t:'ب۪ىٰ' in t,lambda m:'وَتَ{hا}{iب۪ىٰ}','i')
        ent('11:41',lambda t:'جْر۪' in t,lambda m:'{fمُ}جْ{iر۪يٰ}هَا','i')
    if r=='susi': ent('12:5',lambda t:t.startswith('رُ'),lambda m:'رُ{hۥ}{iيۭا}كَ','i')
    if r=='shubah':
        ent('36:1',lambda t:'س' in t,lambda m:re.sub('سٓ','{gسٓ}',m) if '{g' not in m else m,'g')
    return K,n
def add(K,r,D):
    W=I.words(D);T={w[0]:w[1] for p in W for l in p if l for w in l if w[0]};HF=None
    return T
def madd(t,nx):
    """المد المتصل والمنفصل من علامة المد في نص المجمع: سببه همزة قطع بعد حرف المد"""
    o=[]
    for m in re.finditer('([اوي\u0670\u06e5\u06e6ىے]\u0670?)[\u06d6-\u06dc]?\u0653',t):
        rest=t[m.end():];r2=re.sub('^(اْ|ا$|\u0640)','',rest);core=re.sub('[\u06d6-\u06dc\u00a0٠-٩]','',r2)
        if re.match('[ءأإؤئ\u0654\u0655]',r2):
            c=re.sub('^[وف]َ','',re.sub('^أَ(?=[وف])','',t));o.append(('n' if re.match('(يَٰ|هَٰ)\u0653',c) and m.start()<=t.find('ٰ\u0653') and not core.startswith('ئ') else 't',m.start(),m.end()))
        elif not core and re.match('[أإءئؤ]',nx.lstrip('۞\u00a0')): o.append(('n',m.start(),m.end()))
        elif not core and re.search('[\u06d6-\u06dc]',rest): o.append(('n',m.start(),m.end()))
        elif not core and '\u00a0' in rest or not core: o.append(('n',m.start(),m.end()))
    return o
HA={**{f'79:{a}':1 for a in(27,28,29,30,31,32,41,43,44,45)},**{f'91:{a}':1 for a in range(1,16)}}
def main():
    for r in sys.argv[2:]or('warsh','qalun','duri','shubah','susi'):
        K,n=fix(r);D=json.load(open(R+r+'.json'));T=add(K,r,D);last={}
        for k in T: last[k.rsplit(':',1)[0]]=k
        IX={f'{a}:{x[0]}':x for a in K for x in K[a]}
        def newent(k,types,hf,mk,ways=None):
            a,i=k.rsplit(':',1);x=IX.get(k)
            if x:
                x[1]=''.join(dict.fromkeys(x[1]+types));x[3]=mk
                if ways: x[5:]=[ways]
            else:
                x=[int(i),types,hf,mk,[]]+([ways] if ways else []);K.setdefault(a,[]).append(x);K[a].sort(key=lambda z:z[0]);IX[k]=x
        HT=json.load(open(S+'/kids/text.json'));hw=lambda s,a,i:HT[s-1][a-1].split(' ')[i];H_=D['h']
        def hl(k):
            s,a=map(int,k.split(':')[:2]);h=H_[s-1];v=h[a-1] if h else a;v=v[-1] if isinstance(v,list) else v;return hw(s,v,-1)
        def clean(t): return t.split('\u00a0')[0].rstrip('\u06d6\u06d7\u06d8\u06da\u06db') if not t.startswith('۞') else t.split('\u00a0')[1]
        # السكتتان عند حفص: «من راق» و«بل ران» إدغام عند الباقين
        for s,w1 in((75,'مَن'),(83,'بَل')):
            for k in T:
                if k.startswith(f'{s}:') and re.sub('[ْۡ]','',clean(T[k]))==w1:
                    a,i=k.rsplit(':',1);q=f'{a}:{int(i)+1}'
                    if q in T and clean(T[q]).startswith('ر') :
                        c=clean(T[k]);newent(k,'g',{75:hw(75,27,1),83:hw(83,14,1)}[s],c[:c.index(w1[-1])]+'{g'+c[c.index(w1[-1]):]+'}')
                        c=clean(T[q]);m=IX[q][3] if q in IX else c
                        if '{g' not in m and '{i' not in m: newent(q,'g',{75:hw(75,27,2),83:hw(83,14,2)}[s],'{g'+re.match(f'ر[{MK}]*',c)[0]+'}'+c[len(re.match(f"ر[{MK}]*",c)[0]):])
        if r=='shubah':
            for a,nxk in(('68:1','68:1:2'),):
                k=[z for z in T if z.startswith(a+':')][0];c=clean(T[k]);newent(k,'g',hw(68,1,0),'{g'+c+'}');w=clean(T[nxk]);h=re.match(f'و[{MK}]*',w)[0];newent(nxk,'g',hw(68,1,1),'{g'+h+'}'+w[len(h):])
            w=clean(T['36:2:1']) if '36:2:1' in T else None
            if w and w.startswith('و'): h=re.match(f'و[{MK}]*',w)[0];newent('36:2:1','g',hw(36,2,0),'{g'+h+'}'+w[len(h):])
        nh=0
        if r=='warsh':
            for a in HA:
                k=last[a];c=clean(T[k]);m=re.search(f'([\u0621-\u064a][{MK}]*?)(يٰ|ٰ|ا)هَا\u0653?$',c)
                if not m: print('!! رأس آية',a,c);continue
                if k in IX and IX[k][5:]and IX[k][5]==['haa']: nh+=1;continue
                base=IX[k][3] if k in IX else c
                if base!=c: print('معلّم من قبل',a,base)
                newent(k,'j',hl(k),c[:m.start()]+'{j'+m[1]+m[2]+'}'+c[m.end(2):],['haa']);nh+=1
        json.dump(K,open(R+f'kh-{r}.json','w'),ensure_ascii=False,separators=(',',':'))
        print(r,'مواضع عُدّلت',n,'رؤوس الآي',nh)
        if r=='susi': continue
        cnt=collections.Counter()
        def ex(key,t,nx,sg):
            if r!='warsh': return []
            o=[(c,a,b) for c,a,b in madd(t,nx) if not any(a<z[2] and z[1]<b and 's' in z[0] for z in sg)]
            for c,*_ in o: cnt[c]+=1
            return o
        P,st=I.run(S,r,ex);print({k:(v if not isinstance(v,list) else (len(v),v[:6])) for k,v in st.items() if k!='txt'},cnt)
        O=[{k:[[c]+R_ for c,R_,_ in v] for k,v in p.items()} for p in P];json.dump(O,open(R+f'ink-{r}.json','w'),separators=(',',':'));json.dump(st,open(f'{os.path.dirname(os.path.abspath(__file__))}/st-{r}.json','w'),ensure_ascii=False)
        print(os.path.getsize(R+f'ink-{r}.json')//1024,'KB')
main()
