# -*- coding: utf-8 -*-
"""«استكمال القراءة»: يكتب tools/resume.js ويربطه بالرئيسية (اللغات) ومصحف حفص وقارئ الكتب. لا يعمل في الروايات ولا المتون.
المفاتيح (على الجهاز وحده): khadim-mushaf-surah-pos-v1 = {السورة: صفحة المدينة}، وkhadim-mushaf-surah-last-v1 = آخر سورة، وkhadim-book-pos-v1 = {الكتاب: الصفحة}.
بدايات السور من بيانات المصحف نفسها (D.sp). names.txt: أسماء السور مشكّلة للعرض، وتُراجع هنا على أسماء المصحف حرفًا بحرف.
python3 _build/resume/resume_patch.py <site>   (آمن لو اتكرر، ويشغّله finish.sh قبل adult_build)"""
import sys,re,json,os,hashlib
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
rd=lambda p:open(p,encoding='utf-8',newline='').read()
m=rd(S+'/mushaf.html');js_=lambda t,i:json.loads(re.search(r'<script id="%s"[^>]*>(.*?)</script>'%i,t,re.S)[1])
base=js_(m,'data')['names'];ar=[x.replace('_',' ') for x in rd(H+'/names.txt').split()]
bare=lambda t:re.sub('[\u064b-\u0652]','',t)
assert [bare(x) for x in ar]==[bare(x) for x in base],[(a,b) for a,b in zip(ar,base) if bare(a)!=bare(b)]
N={'ar':ar}
for l in('en','ur','fr','id'):N[l]=json.JSONDecoder().raw_decode(re.search(r'const NM=(\[.*)',rd(f'{S}/mushaf-{l}.html'))[1])[0];assert len(N[l])==114,l
off={k:v['o'] for k,v in js_(m,'edd').items() if v.get('o')}
js=rd(H+'/resume.js').replace('__N__',json.dumps(N,ensure_ascii=False,separators=(',',':'))).replace('__OFF__',json.dumps(off))
open(S+'/tools/resume.js','w',encoding='utf-8',newline='').write(js);v=hashlib.md5(js.encode()).hexdigest()[:8]
PDF='<script src="tools/pdf/pdf.min.js"></script>'  # بعده لا قبله: share_patch يضع نفسه قبل أول سكربت
for f in('index','en','ur','mushaf','mushaf-en','mushaf-ur','book'):
    p=f'{S}/{f}.html';t=re.sub(r'<!--rsr-->.*?<!--/rsr-->','',rd(p),flags=re.S);bk=f=='book';k=t.index(PDF)+len(PDF) if bk else t.rindex('</body>')
    t=t[:k]+f'<!--rsr--><script{"" if bk else " defer"} src="tools/resume.js?v={v}"></script><!--/rsr-->'+t[k:]
    open(p,'w',encoding='utf-8',newline='').write(t)
print('resume ok',v)
