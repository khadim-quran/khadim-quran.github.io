# -*- coding: utf-8 -*-
"""القلم والتظليل والتسطير في مصاحف الروايات كانت تُكتب باسم مصحف حفص (المفتاح بلا اسم الرواية)، فلا تظهر بعد إعادة الفتح وتحلّ محل علامات حفص.
وحسابات المزامنة تعرف المتون أيضًا. python3 _build/riwaya/ink_patch.py <مجلد الموقع> (آمن لو اتكرر، من finish.sh)"""
import sys,glob,hashlib,re
S=sys.argv[1];V=hashlib.md5(open(S+'/riwayat/img.js','rb').read()).hexdigest()[:8]
for f in sorted(glob.glob(S+'/*.html')):
    s=o=open(f,encoding='utf-8',newline='').read()
    if 'riwayat' in f.split('/')[-1]:
        for k in('ink','hl','ul'): s=s.replace(f"localStorage.setItem('khadim-mushaf-{k}',",f"localStorage.setItem(LP('{k}'),")
        s=re.sub(r'src="riwayat/img\.js(\?v=\w+)?"',f'src="riwayat/img.js?v={V}"',s)
        assert "setItem('khadim-mushaf-ink'" not in s
    s=s.replace("RWS=['shubah','warsh','qalun','duri','susi'],","RWS=['shubah','warsh','qalun','duri','susi','durrah','shatibiyyah','tayyibah'],").replace("'susi','durrah','shatibiyyah'],","'susi','durrah','shatibiyyah','tayyibah'],").replace(".concat('smch'),LK=",".concat('smch','durrah~smch','shatibiyyah~smch','tayyibah~smch'),LK=").replace("'durrah~smch','shatibiyyah~smch'),LK=","'durrah~smch','shatibiyyah~smch','tayyibah~smch'),LK=").replace("'shatibiyyah','tayyibah'],","'shatibiyyah','tayyibah','tuhfa','jazariyyah'],").replace("'tayyibah~smch'),LK=","'tayyibah~smch','tuhfa~smch','jazariyyah~smch'),LK=")
    if s!=o: open(f,'w',encoding='utf-8',newline='').write(s);print('ink/sync',f)
