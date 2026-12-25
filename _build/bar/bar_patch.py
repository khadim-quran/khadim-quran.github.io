# -*- coding: utf-8 -*-
"""شريط المصحف: زر الرواية الذهبي البارز، وخانة البحث الفاتحة، والشريط السفلي. في حفص والروايات.
python3 _build/bar/bar_patch.py <مجلد الموقع>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,os,re
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__))
css=open(D+'/bar.css',encoding='utf-8').read().strip();js=open(D+'/bar.js',encoding='utf-8').read().strip()
A="new MutationObserver(dress).observe(ti,{childList:true});dress();\n"
for b in('mushaf','riwayat'):
    for l in('','-en','-ur'):
        p=f'{S}/{b}{l}.html';t=open(p,encoding='utf-8',newline='').read()
        t=re.sub(r'<style id="barcss">.*?</style>','',t,flags=re.S);t=re.sub(r'/\*bar0\*/.*?/\*bar1\*/\n','',t,flags=re.S)
        assert t.count(A)==1,(p,t.count(A))
        t=t.replace(A,A+'/*bar0*/'+js+'/*bar1*/\n');i=t.rindex('<script',0,t.index(A));t=t[:i]+'<style id="barcss">'+css+'</style>'+t[i:]
        open(p,'w',encoding='utf-8',newline='').write(t);print('bar ok',b+l)
