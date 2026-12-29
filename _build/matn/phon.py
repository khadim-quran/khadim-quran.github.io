# -*- coding: utf-8 -*-
"""نطق أبيات المتون بأصوات محرك التسميع (tilawa-hafs-v6-45): من نص مشكول إلى مرجع صوتي يقابل المحرك به القارئ.
كل متن = سورة رقم 1، وكل بيت = آية برقمه. يقبل المحرك مرجعًا بديلًا من createTilawa({reference})."""
import re,json,unicodedata
F,K,D_,SH,SK,FT,KT,DT='\u064e','\u0650','\u064f','\u0651','\u0652','\u064b','\u064d','\u064c'
SUN=set('تثدذرزسشصضطظلن');HZ='ءأإؤئ';IKH=set('تثجدذزسشصضطظفقك');QA=dict(ق='Q',ط='T',ب='B',ج='J',د='D')
FIX=[(r'^([وف]?َ?)في$',r'\1فِي'),(r'أَمًّا',r'أَمَّا'),(r'^([وفبلك]?َ?ِ?)هَ?ذَ?ا$',r'\1هَاذَا'),(r'^([وفكبل]?[َِ]?)هَ?ذِهِ?ي?$',r'\1هَاذِهِ'),(r'^([وفكل]?َ?ك?َ?)ذَ?لِكَ?$',r'\1ذَالِكَ'),(r'^([وف]?َ?)لَ?كِن(.*)$',r'\1لَاكِن\2'),(r'رَحْمَن',r'رَحْمَان'),(r'^([وف]?َ?)أ?ُ?و?لَ?ئِكَ?$',r'\1أُلَائِكَ'),(r'إِلَه',r'إِلَاه')]
def norm(w):
    w=unicodedata.normalize('NFC',w);w=re.sub('[\u0640\u200c-\u200f\u06d6-\u06ed]','',w).replace('ٱ','ا').replace('آ','ءَا').replace('ٰ','َا').replace('َٰ','َا')
    w=re.sub('[^\u0621-\u0652]','',w);w=re.sub(r'([\u064b-\u0650\u0652])(\u0651)',r'\2\1',w)
    w=re.sub(r'ا([\u064b\u064e])$',r'\1ا',w);w=re.sub(r'َ+','َ',w)
    w=re.sub(r'^(ا)[\u0652\u064e\u0650\u064f]',r'\1',w) if not re.match(r'^ا[\u064e\u0650\u064f][^ل]',w) else w
    for a,b in FIX: w=re.sub(a,b,w)
    return w
def lets(w):
    o=[]
    for c in w:
        if '\u064b'<=c<='\u0652': 
            if o:o[-1][1]+=c
        else:o.append([c,''])
    return o
def word(w,prev,first):
    """يرجع (قطع، بدأت بهمزة وصل). القطعة: [صوت، تشديد، مد]"""
    L=lets(norm(w));o=[];i=0;wasl=False;n=len(L);pv=prev
    def v():  # آخر حركة
        return o[-1][0] if o else pv
    while i<n:
        c,m=L[i];nx=L[i+1] if i+1<n else None
        if c=='ا' and (i==0 or (i<=2 and not any(x[0] in 'āīū' for x in o) and nx and nx[0]=='ل' and L[i-1][1][-1:] in (F,K) and L[i-1][0] in 'وفبكل' and i+2<n and SK not in L[i-1][1])):
            # ال التعريف أو همزة وصل
            if i==0: wasl=True
            if nx and nx[0]=='ل' and i+2<n and not (nx[1] and nx[1] not in (SK,)) :
                a=L[i+2]
                if a[0]=='ل' and i+3<n and L[i+3][0]=='ه' and i+4>=n: # الله
                    h='ɫ' if (v() or 'a')[-1] in 'aāuū' else 'ل'; o+=[[h,1,0],['ā',0,1]];x=L[i+3];o.append(['ه',0,0]);mk(o,x[1]);i+=4;continue
                if a[0] in SUN: i+=2;L[i][1]=(SH+a[1]) if SH not in a[1] else a[1];continue
                o.append(['ل',0,0]);i+=2;continue
            i+=1;continue
        if c=='ا' and i==1 and nx and SK in nx[1] and L[0][0] in 'وفبكل' and not m: i+=1;continue
        if c=='ا' or c=='ى':
            if m and FT in m: i+=1;continue
            if o and o[-1][0]=='a': o[-1]=['ā',0,1]
            elif o and o[-1][0] in 'āN' : pass
            elif o and c=='ى' and o[-1][0]=='i': o[-1]=['ī',0,1]
            elif o and o[-1][0]=='ū': pass
            elif o and o[-1][0] not in 'aiuāīū': o.append(['ā',0,1])
            i+=1;continue
        if c=='و' and m in('',SK) and o and o[-1][0]=='u': o[-1]=['ū',0,1];i+=1;continue
        if c=='ي' and m in('',SK) and o and o[-1][0]=='i': o[-1]=['ī',0,1];i+=1;continue
        if c=='ل' and nx and nx[0]=='ل' and i+2<n and L[i+2][0]=='ه' and i+3>=n and m in (K,'') and i==0: # لله
            o+=[['ل',0,0],['i',0,0],['ل',1,0],['ā',0,1],['ه',0,0]];mk(o,L[i+2][1]);i+=3;continue
        if c in HZ: c='ء'
        if c=='ة': o.append(['ة',0,0]);mk(o,m);i+=1;continue
        o.append([c,1 if SH in m else 0,0]);mk(o,m);i+=1
    return o,wasl
def mk(o,m):
    for k,x in((F,['a']),(K,['i']),(D_,['u']),(FT,['a','N']),(KT,['i','N']),(DT,['u','N'])):
        if k in m:
            o+= [[y,0,0] for y in x];return
def verse(ws,n):
    P=[];prev=''
    for j,w in enumerate(ws):
        o,wl=word(w,prev,j==0)
        P.append([o,wl]);prev=next((x[0] for x in reversed(o) if x[0]!='N'),prev)
    R=[]
    # الشكل المنفرد والوقف قبل الوصل
    for o,wl in P:
        q=[x[:] for x in o]
        iso=q
        if wl: iso=[['ء',0,0],['a' if True else 'i',0,0]]+q
        wq=[x[:] for x in iso]
        if wq and wq[-1][0]=='N': 
            wq.pop()
            if wq[-1][0]=='a' and not(len(wq)>1 and wq[-2][0]=='ة'): wq[-1]=['ā',0,1]
            else: wq.pop()
        elif wq and wq[-1][0] in 'aiu' and len(wq)>2: wq.pop()
        R.append((iso,wq))
    # الوصل بين الكلمات
    for j in range(len(P)):
        o=P[j][0];nx=P[j+1] if j+1<len(P) else None
        if not o: continue
        if nx and nx[0]:
            no,nwl=nx;f=no[0][0];sak=nwl
            if sak and o[-1][0] in 'āīū': o[-1]=[dict(ā='a',ī='i',ū='u')[o[-1][0]],0,0]
            elif sak and o[-1][0]=='N': o[-1]=['ن',0,0];o.append(['i',0,0])
            elif sak and o[-1][0] not in 'aiu': o.append(['u' if o[-1][0]=='م' else 'a' if ''.join(x[0] for x in o)=='مiن' else 'i',0,0])
            elif len(o)>2 and o[-2][0]=='ه' and o[-1][0] in 'ui' and o[-3][0] in 'aiu' and not sak: o[-1]=[dict(u='ū',i='ī')[o[-1][0]],0,1]
            if o[-1][0] in('N','ن') :
                if f in 'يومن' : o.pop();no[0][1]=2
                elif f in 'لر': o.pop();no[0][1]=1
                elif f=='ب': o[-1]=['ɱ',2,0]
                elif f in IKH: o[-1]=['ŋ',2,0]
                else:o[-1]=['ن',0,0]
            elif o[-1][0]=='م' and not o[-1][1]:
                if f=='ب':o[-1]=['ɱ',2,0]
                elif f=='م':o.pop();no[0][1]=2
            elif o and o[-1][0]==f and f not in 'aiuāīū' and not o[-1][1]: o.pop();no[0][1]=1
        elif o[-1][0]=='N':
            o.pop()
            if o[-1][0]=='a':o[-1]=['ā',0,1]
        elif len(o)>1 and o[-1][0] in 'aiu': o[-1]=[dict(u='ū',i='ī',a='ā')[o[-1][0]],0,1]  # رويّ البيت ممدود
    def fin(o,end=False):
        s=[];
        for i,(c,g,md) in enumerate(o):
            a=o[i+1][0] if i+1<len(o) else None;p=o[i-1][0] if i else ''
            nz=0
            if c=='N': c='ن'
            if c=='ة': c='ت' if a and a in 'aiu' else 'ه'
            vow=a is not None and a in 'aiuāīū'
            if c=='ن' and a and not vow and not g and a!='ن':
                if a in IKH:c='ŋ';nz=1
                elif a=='ب':c='ɱ';nz=1
            elif c=='م' and a=='ب' and not g:c='ɱ';nz=1
            if g==2 or(g and c in 'نم'):nz=1
            if c=='ر': c='ʀ' if (a if vow else p or 'a') in 'aāuū' or (not vow and p not in 'aiuāīū' and i>1 and o[i-2][0] in 'aāuū') else 'ر'
            if c in QA and not vow and (a is not None or end) and not g: c=QA[c]
            s.append((c,'1' if g and c not in 'ŋɱ' else '0',str(nz),str(md)))
        return s
    out=[]
    for j,(w,(o,wl)) in enumerate(zip(ws,P)):
        s=fin(o);iso,wq=R[j];q=''.join(x[0] for x in fin(wq,True));z=''.join(x[0] for x in fin(iso))
        out.append((w,s,[q] if q else [],[q,z] if z!=q else [q]))
    return out
def asset(verses,name,base):
    ay=[]
    for n,(a,b) in enumerate(verses,1):
        ws=a.split()+b.split();p='';o=[];H=['','',''];iso=[];wf=[]
        for w,s,q,z in verse(ws,n):
            o.append(len(p));p+=''.join(x[0] for x in s)
            for k in range(3):H[k]+=''.join(x[k+1] for x in s)
            wf.append(q);iso.append(z)
        ay.append(dict(s=1,a=n,w=ws,p=p,o=o,iso=iso,waqf=wf,wm=[0]*len(ws),we='',holds=dict(gem=H[0],nasal=H[1],madd=H[2],qalqalah_ctx='0'*len(p),tafkheem_ctx='0'*len(p))))
    r={k:base[k] for k in('profile','capabilities','inventory','holds_schema')};r['version']='matn-'+name;r['ayahs']=ay;return r
if __name__=='__main__':
    import sys
    t=json.load(open(sys.argv[1]))
    for n in map(int,sys.argv[2:]):
        v=t[n-1];print(n,' '.join(w+'='+''.join(x[0]+("'" if x[1]=='1' else '') for x in s) for w,s,q,z in verse((v[0]+' '+v[1]).split(),n)))
