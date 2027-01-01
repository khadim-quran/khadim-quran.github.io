# -*- coding: utf-8 -*-
"""«تقرير الأسبوع» في الإعدادات للمالك وحده: ينسخ _build/home/weekly.js إلى tools/weekly.js ويضيفه للصفحة العربية.
البصمة ?v للسكربت، وdata-wv بصمة weekly.json (الملف في الجذر يُحرَّر باليد أسبوعيًا ولا يولّده البناء). آمن لو اتكرر."""
import sys,os,re,hashlib,shutil
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__))
shutil.copyfile(D+'/weekly.js',S+'/tools/weekly.js')
h=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest()[:8]
wv=h(S+'/weekly.json') if os.path.exists(S+'/weekly.json') else ''
tag='<!--wk--><script src="tools/weekly.js?v=%s" data-wv="%s" defer></script><!--/wk-->'%(h(S+'/tools/weekly.js'),wv)
p=S+'/index.html';x=open(p,encoding='utf-8').read()
x=re.sub(r'<!--wk-->.*?<!--/wk-->','',x,flags=re.S);i=x.rindex('</body>');x=x[:i]+tag+x[i:]
open(p,'w',encoding='utf-8').write(x);print('weekly',wv)
