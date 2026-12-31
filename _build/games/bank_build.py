# يبني kids/bank-<لغة>.json من بنك أسئلة البرنامج نفسه (المتشابهات، وتتابع الآيات، واللطائف). الجديد في البنك يدخل وحده مع كل تشغيل
import json,re,sys
S=sys.argv[1]
# أسئلة الرسم والإعراب والتعليل: تبقى في «أسئلتي» ولا تدخل الألعاب
HARD=set('ail16 ail17 ail20 l3 l4 l5 l7 l14 l15 ail1 ail4 ail5 ail8 ail9 ail11 ail12 ail13 ail15 aih31 aih33 aic34 aic22 aic10'.split());EASYL=set('l1 l8 l9 l11 l12 aih34 aih35'.split());PL={'ail2':(3,7),'ail3':(3,33)}
def data(f):
    x=open(S+'/'+f,encoding='utf8').read();D=json.loads(re.search(r'<script id="data"[^>]*>(.*?)</script>',x,re.S).group(1));return D['q']+D['ai']['q'],D['g'],D.get('gv',{})
AR={q['id']:q for q in data('index.html')[0]}
def place(q):
    for z in [q.get('stem')]+(q.get('rev') or []):
        if z and z.get('u'):return divmod(z['u'],1000)
    if q['id'] in PL:return PL[q['id']]
    m=re.search(r'(البقرة|آل عمران)\s+(\d+)',q.get('loc','')+' '+q['q']);return({'البقرة':2,'آل عمران':3}[m[1]],int(m[2])) if m else None
for lg,f in(('ar','index.html'),('en','en.html'),('ur','ur.html'),('fr','fr.html'),('id','id.html')):
    Q,G,_=data(f);out=[];drop=0
    for q in Q:
        if q['sec'] not in 'abcl' or q['id'] in HARD:continue
        p=place(AR.get(q['id'],q))
        if not p or q.get('gap') or max(len(o) for o in q['o'])>105 or '⟦' in q['q']+''.join(q['o']):drop+=1;continue
        st=q.get('stem');h=''
        if st:h=('' if st.get('full_start') else '… ')+' '.join(st['w'][-22:]) if len(st['w'])<=22 else '… '+' '.join(st['w'][-20:])
        elif 'أَكْمِلْ' in AR.get(q['id'],q)['q'] or 'الناقص' in AR.get(q['id'],q)['q']:drop+=1;continue
        out.append({'i':q['id'],'y':q['sec'],'s':p[0],'a':p[1],'v':3 if q['sec']=='l' and q['id'] not in EASYL else 2 if q['sec'] in'cl' else 1,'q':re.sub(r'\s*…$',' …',q['q']),'h':h,'o':q['o'],'c':q['c'],'n':q.get('n','')})
    gm=[]
    for g in G:
        if g['k']=='match':gm.append({'k':'m','t':g['t'],'p':g['p']})
    json.dump({'q':out,'g':gm},open(f'{S}/kids/bank-{lg}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    from collections import Counter;print('bank',lg,len(out),dict(Counter(o['y'] for o in out)),'surahs',dict(Counter(o['s'] for o in out)),'dropped',drop,'match',len(gm))
