import sys,json;sys.path.insert(0,'/home/claude/btn/_build/riwaya')
import inkmap as I,cairosvg,io
from pg import load,path
from PIL import Image
S='/home/claude/btn/riwayat/';W=None
def setup(r='warsh'):
    global W,R;R=r;W=I.words(json.load(open(S+r+'.json')))
    global WH;WH={}
    for pi,P in enumerate(W):
        for li,L in enumerate(P):
            j=0
            for w in L or []:
                if w[0]: WH[w[0]]=(pi,li,j,w[1]);j+=2
                if w[2]: j+=2
PAD=3
def crop(key,O,h=70):
    pi,li,j,t=WH[key];g=load(R,pi+1,S[:-1]);X=g['x'][li];x0,x1=X[j]/10,X[j+1]/10;tp=g.get('t');y=g['l'][li]-4
    if tp and y<tp[0]: y-=tp[1]
    vx,vy=g['v'];SS=g['g'][1]+g['g'][2];e=O[pi].get(key,[]) if O else [];col={}
    b=[f'<path d="{path(s)}" fill="#222"/>' for s in SS if (lambda q:q[2]-vx>x0-PAD and q[0]-vx<x1+PAD)(I.bbox(s))]
    C={'n':'#7a3cff','t':'#7a3cff','s':'#ff6500','i':'#e00','g':'#00f','r':'#0a2','l':'#36f','b':'#0be','e':'#8a0','j':'#e00'}
    d=[]
    for q in e:
        for c in q[1:]:
            k=C.get(q[0][-1],'#f0f')
            if c[0]=='o': d.append(f'<circle cx="{c[1]}" cy="{c[2]}" r="70" fill="{k}"/>');continue
            cl=''
            if len(c)>1:
                l=-1e6 if c[1] is None else c[1];r=1e6 if c[2] is None else c[2];i=len(d);d.append(f'<clipPath id="k{i}"><rect x="{l}" y="-1e6" width="{r-l}" height="3e6"/></clipPath>');cl=f' clip-path="url(#k{i})"'
            d.append(f'<g{cl}><path d="{"".join(path(SS[z]) for z in c[0])}" fill="{k}"/></g>')
    vb=f'{(x0+vx-PAD)*50} {(y+vy-22)*50} {(x1-x0+2*PAD)*50} {44*50}'
    p=cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{(x1-x0+2*PAD)/44*h*2:.0f}" height="{h*2}"><rect x="-1e6" y="-1e6" width="3e6" height="3e6" fill="#fff"/>{"".join(b)}{"".join(d)}</svg>'.encode())
    return Image.open(io.BytesIO(p)).convert('RGB')
def sheet(keys,O,out,wd=1500,h=65):
    from PIL import ImageDraw
    im=Image.new('RGB',(wd,9000),'white');dr=ImageDraw.Draw(im);x=y=0
    for k in keys:
        c=crop(k,O,h)
        if x+c.width>wd: x=0;y+=h*2+18
        im.paste(c,(x,y+14));dr.text((x+2,y),k,fill='red');x+=c.width+12
    im.crop((0,0,wd,y+h*2+20)).save(out)
