# -*- coding: utf-8 -*-
"""يبني tools/ramadan-{ar,en,ur,fr,id}.json من items.py. الآيات من نص المصحف في kids/text.json وترجماتها من verses.json.
python3 _build/ramadan/ramadan_build.py <مجلد الموقع>"""
import sys,os,json
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);from items import H,C
Q=json.load(open(S+'/kids/text.json',encoding='utf-8'));V=json.load(open(D+'/verses.json',encoding='utf-8'))
N=dict(b=['صحيح البخاري','Sahih al-Bukhari','صحیح بخاری','Sahih al-Boukhari','Sahih al-Bukhari'],m=['صحيح مسلم','Sahih Muslim','صحیح مسلم','Sahih Mouslim','Sahih Muslim'],t=['سنن الترمذي','Jami at-Tirmidhi','جامع ترمذی','Jami at-Tirmidhi','Jami at-Tirmidzi'])
SN={2:['البقرة','Al-Baqarah','البقرہ','Al-Baqara','Al-Baqarah'],97:['القدر','Al-Qadr','القدر','Al-Qadr','Al-Qadr']}
for i,l in enumerate(['ar','en','ur','fr','id']):
    h=[]
    for x in H:
        k,r=x[2][0],x[2][1:]
        if k=='q':
            a,b=map(int,r.split(':'));h.append([x[0],x[1],Q[a-1][b-1],SN[a][i]+(f' {b}' if i in(0,2) else f' {a}:{b}'),1]+([V[r][l]] if i else []))
        else:h.append([x[0],x[1],x[3+i] if i or '«' in x[3] else '«'+x[3]+'»',N[k][i]+' '+r])
    json.dump({'h':h,'c':[[x[0],x[1],x[2+i]] for x in C]},open(S+f'/tools/ramadan-{l}.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('ramadan',len(H),len(C))
