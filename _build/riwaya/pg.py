import zlib,struct,json,sys
def load(r,p,S='/home/claude/site/riwayat'):
    b=zlib.decompress(open(f'{S}/pg/{r}/{p:03d}.bin','rb').read(),-15);i=0;R=[]
    for g in range(3):
        n,lx,ly=struct.unpack_from('<III',b,i);i+=12;op=i;i+=(n+3)>>2;a=i;c=i+lx;i=c+ly;x=y=sx=sy=0;subs=[];cur=None
        def rd(q):
            v=h=0
            while 1:
                z=b[q];q+=1;v|=(z&127)<<h;h+=7
                if z<128:break
            return (v>>1)^-(v&1),q
        for q in range(n):
            t=b[op+(q>>2)]>>2*(q&3)&3
            if t==3: cur.append(('Z',));x,y=sx,sy;continue
            P=[]
            for k in range(3 if t==2 else 1):
                d,a=rd(a);x+=d;d,c=rd(c);y+=d;P.append((x,y))
            if t==0: sx,sy=x,y;cur=[];subs.append(cur)
            cur.append(('MLC'[t],P))
        R.append(subs)
    w=json.loads(b[i:]);w['g']=R;return w
def bbox(s):
    X=[p[0] for c in s if len(c)>1 for p in c[1]];Y=[p[1] for c in s if len(c)>1 for p in c[1]];return min(X)/50,min(Y)/50,max(X)/50,max(Y)/50
def path(s): return ''.join('Z' if len(c)==1 else c[0]+' '.join(f'{a} {b}' for a,b in c[1]) for c in s)
