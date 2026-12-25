# الرئيسية المبسّطة وباب «العب وتحدَّ». يُشغَّل على مجلد الموقع بعد people_patch وpersons_patch، وآمن لو تكرر: python3 _build/games/home_patch.py .
import sys,re,os,subprocess
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));g=open(D+'/home.html',encoding='utf8').read().strip()
for f in('index.html','en.html','ur.html'):
    p=S+'/'+f;x=open(p,encoding='utf8').read();x=re.sub(r'<!--homex-->.*?<!--/homex-->','',x,flags=re.S);j=x.rindex('</body>');open(p,'w',encoding='utf8').write(x[:j]+g+x[j:])
P=S+'/kids.html';t=open(P,encoding='utf8').read()
if '/*go1*/' not in t:
    a='else kid()?home():who()}';assert t.count(a)==1
    # روابط مباشرة من الرئيسية: الحفظ، والتحدي، واللعب مع الغير
    t=t.replace(a,"else if(!kid())who();else{/*go1*/const q=new URLSearchParams(location.search).get('go'),f={hifz:[qhome],games:[games],z:[play,'z',0],team:[team]}[q];if(q)history.replaceState(null,'',location.pathname);if(f){pSet();if(hzHas(kid()))go(...f);else hz(()=>go(...f))}else home()}}");open(P,'w',encoding='utf8').write(t)
os.makedirs(S+'/kids/who',exist_ok=True)
i=t.index('const ART=(()=>{');js=t[i:t.index('module.exports=ART')]
subprocess.run(['node','-e',js+"\nfor(const [w,p] of [['b','wave'],['g','cheer'],['y','like']])require('fs').writeFileSync(process.argv[1]+'/'+w+'2.svg',ART.kid(w,p).replace('<svg ','<svg xmlns=\"http://www.w3.org/2000/svg\" '))",S+'/kids/who'],check=True);print('home ok')
