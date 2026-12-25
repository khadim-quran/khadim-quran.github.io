# البولينج. بعد match_patch.py، وآمن لو تكرر
import sys,re,os
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));js=open(D+'/bowl.js',encoding='utf8').read().strip();P=S+'/kids.html';t=open(P,encoding='utf8').read()
CSS='/*bowl1*/'+open(D+'/bowl.css',encoding='utf8').read().strip()+'/*/bowl1*/'
if '/*bowl0*/' in t:t=re.sub(r'/\*bowl0\*/.*?/\*/bowl0\*/',lambda m:js,t,flags=re.S);t=re.sub(r'/\*bowl1\*/.*?/\*/bowl1\*/',lambda m:CSS,t,flags=re.S)
else:
    def r(a,b,n=1):
        global t;assert t.count(a)==n,(a,t.count(a));t=t.replace(a,b)
    r('function aend(t){',js+'\nfunction aend(t){');i=t.index('</style></head>');t=t[:i]+CSS+t[i:]
    r("if(t==='m')return fball();","if(t==='m')return fball();if(t==='w')return bowl();")
    r("['m','c','s','v','f','b'].map((k,i)=>`<button class=\"t${[2,1,0,4,5,3][i]}\"","['m','w','c','s','v','f','b'].map((k,i)=>`<button class=\"t${[2,3,1,0,4,5,2][i]}\"")
# ترجمة «قصار السور أو أقل» في الفرنسية والإندونيسية
for k,a,b in (('fr','Pas encore commencé','Petites sourates ou moins'),('id','Belum mulai','Surah pendek atau kurang')):
    t=re.sub(r'(ed:"[^"]*",no:)"'+a+'"',lambda m:m[1]+'"'+b+'"',t)
open(P,'w',encoding='utf8').write(t);print('bowl ok')
