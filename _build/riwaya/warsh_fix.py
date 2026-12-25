# -*- coding: utf-8 -*-
"""إكمال ألوان ورش من مقابلة ملف الشيخ كلمةً كلمةً (25 ديسمبر 2026). warsh_marks.json ناتج المقابلة: {الموضع: النص المعلّم}
python3 _build/riwaya/warsh_fix.py <مجلد الموقع>   (آمن لو اتكرر). وبعده ink_warsh.py لخريطة الحبر."""
import json,os,re,sys
S=sys.argv[1];D=os.path.dirname(os.path.abspath(__file__));p=S+'/riwayat/kh-warsh.json'
K=json.load(open(p,encoding='utf-8'));N=json.load(open(D+'/warsh_marks.json',encoding='utf-8'));n=0
for k,(hf,mk) in N.items():
    a,i=k.rsplit(':',1);i=int(i);ty=''.join(dict.fromkeys(''.join(re.findall(r'\{([a-z]+)',mk))));L=K.setdefault(a,[]);x=next((x for x in L if x[0]==i),None)
    if x:
        if x[3]!=mk: x[1]=ty+''.join(c for c in x[1] if c=='j' and c not in ty);x[3]=mk;n+=1
    else: L.append([i,ty,hf,mk,[]]);L.sort(key=lambda z:z[0]);n+=1
K=dict(sorted(K.items(),key=lambda z:tuple(map(int,z[0].split(':')))))
json.dump(K,open(p,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print('عُدّل',n)
