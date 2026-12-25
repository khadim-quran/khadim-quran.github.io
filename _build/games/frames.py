# زخارف «مصحفي» الهادئة: رسم أصلي، تُستعمل إطارًا حول الصفحة فقط، ولا تمس النص
def flower(x,y,c,s=1):
    p=''.join(f'<ellipse cy="-6" rx="4.2" ry="5.6" transform="rotate({a})"/>' for a in range(0,360,72))
    return f'<g transform="translate({x} {y}) scale({s})"><g fill="{c}">{p}</g><circle r="3" fill="#f3cf6b"/></g>'
def leaf(x,y,r,c,s=1): return f'<path transform="translate({x} {y}) rotate({r}) scale({s})" d="M0 0Q8-9 20 0 8 9 0 0z" fill="{c}"/>'
def star(x,y,r,c,n=5,k=.45,rot=-90):
    import math
    return '<polygon fill="%s" points="%s"/>'%(c,' '.join('%.1f,%.1f'%(x+math.cos(math.radians(rot+i*180/n))*(r if i%2==0 else r*k),y+math.sin(math.radians(rot+i*180/n))*(r if i%2==0 else r*k)) for i in range(2*n)))
def moon(x,y,r,c): return f'<path d="M{x+r*.45:.1f} {y-r*.85:.1f}a{r} {r} 0 1 0 0 {r*1.7:.1f}a{r*.78:.1f} {r*.78:.1f} 0 1 1 0-{r*1.7:.1f}z" fill="{c}"/>'
def svg(bg,line,gold,edge,corner):
    W=300;B=60
    e=''.join(f'<g transform="rotate({r} 150 150)">{edge()}</g>' for r in (0,90,180,270))
    c=''.join(f'<g transform="translate({x} {y})">{corner()}</g>' for x in (30,270) for y in (30,270))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300" viewBox="0 0 300 300"><path fill-rule="evenodd" fill="{bg}" d="M0 0h300v300H0zM54 54v192h192V54z"/>'
     f'<rect x="3" y="3" width="294" height="294" fill="none" stroke="{line}" stroke-width="4"/><rect x="9" y="9" width="282" height="282" fill="none" stroke="{gold}" stroke-width="2.5"/>'
     f'<rect x="51" y="51" width="198" height="198" fill="none" stroke="{gold}" stroke-width="3"/><rect x="56" y="56" width="188" height="188" fill="none" stroke="{line}" stroke-width="2.5"/>{e}{c}</svg>')
def bst():
    g='#5fa97a';d='#2f7d57'
    def edge():
        o='<path d="M60 30Q75 18 90 30T120 30T150 30T180 30T210 30T240 30" fill="none" stroke="%s" stroke-width="2.6"/>'%d
        for i in range(3):
            x=60+60*i; o+=leaf(x+13,25,-38,g,.62)+leaf(x+43,35,38,g,.62)+flower(x+30,30,['#f2a7b5','#f7c795','#c3aee6'][i],1.05)
        return o
    def corner(): return '<circle r="19" fill="#fffdf4" stroke="#cfa544" stroke-width="2.5"/>'+''.join(leaf(0,0,a,g,.8) for a in (45,135,225,315))+flower(0,0,'#ee8ea2',1.35)
    return svg('#e4f3e2',d,'#cfa544',edge,corner)
def sma():
    def edge():
        o=''
        for i in range(3):
            x=60+60*i
            o+=star(x+30,30,10,'#f3cf6b')+f'<circle cx="{x+10}" cy="22" r="2.4" fill="#fff"/><circle cx="{x+50}" cy="38" r="2.4" fill="#fff"/><circle cx="{x}" cy="30" r="3.2" fill="#9fc3e8"/><circle cx="{x+60}" cy="30" r="3.2" fill="#9fc3e8"/>'
        return o
    def corner(): return '<circle r="19" fill="#fbfdff" stroke="#e0b95a" stroke-width="2.5"/>'+moon(-1,0,12,'#e9bf55')+star(8,0,5.5,'#e9bf55')
    return svg('#4d7fb3','#2f5f93','#e6c776',edge,corner)
def nor():
    def edge():
        o=''
        for i in range(3):
            x=60+60*i
            o+=star(x+30,30,14,'#8a3b56',4,.72,-90)+star(x+30,30,14,'#8a3b56',4,.72,-45)+star(x+30,30,7,'#f0d28a',8,.6)+f'<path d="M{x} 20l8 10-8 10-8-10z" fill="#cfa544"/><path d="M{x+60} 20l8 10-8 10-8-10z" fill="#cfa544"/>'
        return o
    def corner(): return '<circle r="19" fill="#fffaf0" stroke="#cfa544" stroke-width="2.5"/>'+star(0,0,16,'#8a3b56',4,.72,-90)+star(0,0,16,'#8a3b56',4,.72,-45)+star(0,0,8,'#f0d28a',8,.6)
    return svg('#f7e6e6','#8a3b56','#cfa544',edge,corner)
F={'bst':bst(),'sma':sma(),'nor':nor()}
if __name__=='__main__':
    for k,v in F.items(): open(k+'.svg','w').write(v)
