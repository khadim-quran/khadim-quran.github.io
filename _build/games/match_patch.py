# مباراة كرة القدم. بعد snake_patch.py، وآمن لو تكرر
import sys,re,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));js=open(D+'/match.js',encoding='utf8').read().strip();P=S+'/kids.html';t=open(P,encoding='utf8').read()
CSS='/*match1*/'+open(D+'/match.css',encoding='utf8').read().strip()+'/*/match1*/'
if '/*match0*/' in t:t=re.sub(r'/\*match0\*/.*?/\*/match0\*/',lambda m:js,t,flags=re.S);t=re.sub(r'/\*match1\*/.*?/\*/match1\*/',lambda m:CSS,t,flags=re.S)
else:
    def r(a,b,n=1):
        global t;assert t.count(a)==n,(a,t.count(a));t=t.replace(a,b)
    r('function aend(t){',js+'\nfunction aend(t){');i=t.index('</style></head>');t=t[:i]+CSS+t[i:]
    r("if(t==='s')return snk();","if(t==='s')return snk();if(t==='m')return fball();")
    r("['c','v','s','f','b'].map((k,i)=>`<button class=\"t${[1,4,2,0,3][i]}\"","['m','c','s','v','f','b'].map((k,i)=>`<button class=\"t${[2,1,0,4,5,3][i]}\"")
open(P,'w',encoding='utf8').write(t);print('match ok')
