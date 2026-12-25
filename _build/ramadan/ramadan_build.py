# -*- coding: utf-8 -*-
"""يبني tools/ramadan-{ar,en,ur,fr,id}.json من items.py. الآيات من نص المصحف في kids/text.json وترجماتها من verses.json.
python3 _build/ramadan/ramadan_build.py <مجلد الموقع>"""
import sys,os,json
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);sys.dont_write_bytecode=True;from items import H,C;from section import S as SEC,NOTE
Q=json.load(open(S+'/kids/text.json',encoding='utf-8'));V=json.load(open(D+'/verses.json',encoding='utf-8'))
N=dict(b=['صحيح البخاري','Sahih al-Bukhari','صحیح بخاری','Sahih al-Boukhari','Sahih al-Bukhari'],m=['صحيح مسلم','Sahih Muslim','صحیح مسلم','Sahih Mouslim','Sahih Muslim'],t=['سنن الترمذي','Jami at-Tirmidhi','جامع ترمذی','Jami at-Tirmidhi','Jami at-Tirmidzi'])
SN={2:['البقرة','Al-Baqarah','البقرہ','Al-Baqara','Al-Baqarah'],97:['القدر','Al-Qadr','القدر','Al-Qadr','Al-Qadr']}
BK=['الفقه الميسر، ص ','Al-Fiqh al-Muyassar, p. ','الفقہ المیسر، ص ','Al-Fiqh al-Mouyassar, p. ','Al-Fiqh al-Muyassar, hlm. '];JN=['مجمع الفقه الإسلامي الدولي، الدورة العاشرة، 1997','International Islamic Fiqh Academy, 10th session, 1997','بین الاقوامی اسلامی فقہ اکیڈمی، دسواں اجلاس، 1997','Académie internationale du fiqh islamique, 10e session, 1997','Akademi Fikih Islam Internasional, sidang ke-10, 1997'];DN=['دار الإفتاء المصرية، فتوى ','Dar al-Ifta, Egypt, fatwa ','دار الافتاء مصر، فتویٰ ','Dar al-Ifta, Égypte, fatwa ','Dar al-Ifta Mesir, fatwa ']
def refs(x,i):
    o=[];f=[c[1:] for c in x.split() if c[0]=='F']
    for c in x.split():
        if c[0] in N:o.append(N[c[0]][i]+' '+c[1:])
        elif c=='J':o.append(JN[i])
        elif c[0]=='D':o.append(DN[i]+c[1:])
    if f:o.append(BK[i]+('، ' if i in(0,2) else ', ').join(f))
    return ' · '.join(o)
for i,l in enumerate(['ar','en','ur','fr','id']):
    h=[]
    for x in H:
        k,r=x[2][0],x[2][1:]
        if k=='q':
            a,b=map(int,r.split(':'));h.append([x[0],x[1],Q[a-1][b-1],SN[a][i]+(f' {b}' if i in(0,2) else f' {a}:{b}'),1]+([V[r][l]] if i else []))
        else:h.append([x[0],x[1],x[3+i] if i or '«' in x[3] else '«'+x[3]+'»',N[k][i]+' '+r])
    s=[{'k':k,'t':t[i],'q':[[q[i],a[i],refs(rf,i)] for rf,q,a in L]} for k,t,L in SEC]
    json.dump({'s':s,'n':NOTE[i],'h':h,'c':[[x[0],x[1],x[2+i]] for x in C]},open(S+f'/tools/ramadan-{l}.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('ramadan',len(H),len(C),sum(len(x[2]) for x in SEC))
