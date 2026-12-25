import pickle,re,collections,json
from both import mine,out,M
from lt import R
N='MRSBEDGL';A=collections.defaultdict(list);B=collections.defaultdict(list)
for k,t,y in R:
    if k not in out: A['nomatch'].append(k);continue
    T,U,c=out[k];m=mine(k);h=set(c.upper())&set(N);o=set().union(*m[1]) if m else set()
    H=set(c)&set(N)
    for z in H-o:A[z].append((k,T,c,M.get(k,['']*4)[3]))
    for z in o-h:B[z].append((k,T,c,M.get(k,['']*4)[3]))
for n,D in(('SHEIKH ONLY',A),('OURS ONLY',B)):
    print('=====',n)
    for z,v in D.items():
        print('##',z,len(v))
        if z=='nomatch': print(v);continue
        g=collections.OrderedDict()
        for k,T,c,x in v: g.setdefault((re.sub('[\u06d6-\u06dc]','',T),c,x),[]).append(k)
        for q,ks in g.items(): print(' ',*q,'|',' '.join(ks[:4]),f'({len(ks)})' if len(ks)>4 else '')
