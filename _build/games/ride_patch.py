# رحلة السيارة، والكرة لا تقع. بعد cup_patch.py، وآمن لو تكرر
import sys,re,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));js=open(D+'/ride.js',encoding='utf8').read().strip();P=S+'/kids.html';t=open(P,encoding='utf8').read()
CSS='/*ride1*/'+re.sub(r'\n\s*','',open(D+'/ride.css',encoding='utf8').read())+'/*/ride1*/'
if '/*ride0*/' in t:t=re.sub(r'/\*ride0\*/.*?/\*/ride0\*/',lambda m:js,t,flags=re.S);t=re.sub(r'/\*ride1\*/.*?/\*/ride1\*/',lambda m:CSS,t,flags=re.S)
else:
    def r(a,b,n=1):
        global t;assert t.count(a)==n,(a,t.count(a));t=t.replace(a,b)
    a='function aend(t){';r(a,js+'\n'+a);i=t.index('</style></head>');t=t[:i]+CSS+t[i:]
    r("async function arc(t){view='arc';","async function arc(t){if(t==='c')return ride();if(t==='v')return ball2();view='arc';")
    r("<div class=\"gg ag\">${['s','f','b','c'].map((k,i)=>`<button class=\"t${[2,0,3,1][i]}\"","<div class=\"gg ag a5\">${['c','v','s','f','b'].map((k,i)=>`<button class=\"t${[1,4,2,0,3][i]}\"")
open(P,'w',encoding='utf8').write(t);print('ride ok')
