# الثعبان بعوالمه الستة. بعد ride_patch.py، وآمن لو تكرر
import sys,re,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));js=open(D+'/snake.js',encoding='utf8').read().strip();P=S+'/kids.html';t=open(P,encoding='utf8').read()
CSS='/*snake1*/'+open(D+'/snake.css',encoding='utf8').read().strip()+'/*/snake1*/'
if '/*snake0*/' in t:t=re.sub(r'/\*snake0\*/.*?/\*/snake0\*/',lambda m:js,t,flags=re.S);t=re.sub(r'/\*snake1\*/.*?/\*/snake1\*/',lambda m:CSS,t,flags=re.S)
else:
    def r(a,b,n=1):
        global t;assert t.count(a)==n,(a,t.count(a));t=t.replace(a,b)
    r('function aend(t){',js+'\nfunction aend(t){');i=t.index('</style></head>');t=t[:i]+CSS+t[i:]
    r("if(t==='v')return ball2();","if(t==='v')return ball2();if(t==='s')return snk();")
open(P,'w',encoding='utf8').write(t);print('snake ok')
