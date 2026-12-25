# -*- coding: utf-8 -*-
"""tools/season.js و tools/season-{ar,en,ur,fr,id}.json   python3 _build/seasons/seasons_build.py <مجلد الموقع>"""
import sys,os,json,shutil
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));sys.dont_write_bytecode=True;sys.path.insert(0,D);from content import B,W,U,TK,G
N=dict(b=['صحيح البخاري','Sahih al-Bukhari','صحیح بخاری','Sahih al-Boukhari','Sahih al-Bukhari'],m=['صحيح مسلم','Sahih Muslim','صحیح مسلم','Sahih Mouslim','Sahih Muslim'])
for i,l in enumerate(['ar','en','ur','fr','id']):
    json.dump({'b':{k:[x[i] for x in v] for k,v in B.items()},'w':{k:[[x[i],N[r[0]][i]+' '+r[1:] if r else ''] for r,x in v] for k,v in W.items()},'u':{k:v[i] for k,v in U.items()},'g':{k:v[i] for k,v in G.items()},'tk':TK},open(S+f'/tools/season-{l}.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
shutil.copy(D+'/season.js',S+'/tools/season.js');print('seasons',len(B))
