# نِسب صفحات ملفات الكتب (الطول إلى العرض) حتى لا تقفز الصفحة في القارئ: python3 _build/books/pages.py .   (يحتاج pymupdf)
import sys,os,glob,json,pymupdf
S=sys.argv[1];o={}
for p in sorted(glob.glob(S+'/books/*.pdf')):
    d=pymupdf.open(p);o[os.path.basename(p)[:-4]]=[round(q.rect.height/q.rect.width,3) for q in d]
json.dump(o,open(os.path.dirname(os.path.abspath(__file__))+'/pages.json','w'),separators=(',',':'))
