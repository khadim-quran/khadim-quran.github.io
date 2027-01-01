# -*- coding: utf-8 -*-
"""صور معاينة الكتب s/img/b-<id>.jpg بـ Pillow (بديل og.py حين لا يتوفر متصفح)، بنفس شكل og.py: الغلاف، «من المكتبة»، العنوان والمؤلف من books/list.json.
python3 _build/share/og_book_pil.py <الموقع> <id> [id ...]"""
import sys,json
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1];IDS=sys.argv[2:]
L=json.load(open(S+'/books/list.json',encoding='utf-8'))
FA=S+'/fonts/messiri-ar-700.woff2'
def F(n):return ImageFont.truetype(FA,n,layout_engine=ImageFont.Layout.RAQM)
MAR=(107,26,44);GOLD=(211,178,114);CRM=(255,250,240);GRAY=(95,80,72);DG=(150,110,40)
W,H=1200,630;BAND=110
def wrap(dr,t,f,w):
    L=[];cur=''
    for x in t.split(' '):
        n=(cur+' '+x).strip()
        if dr.textlength(n,font=f,direction='rtl')<=w:cur=n
        else:L.append(cur);cur=x
    L.append(cur);return L
for i in IDS:
    m=L[i];t=m['t']['ar'];a=m.get('a',{}).get('ar','')
    im=Image.new('RGB',(W,H),MAR);dr=ImageDraw.Draw(im)
    dr.rectangle((12,12,W-12,H-BAND),fill=CRM);dr.rectangle((22,22,W-22,H-BAND-10),outline=GOLD,width=3)
    cv=Image.open(f'{S}/books/covers/{i}.webp').convert('RGB');ch=430;cw=int(cv.width*ch/cv.height)
    if cw>310:cw=310;ch=int(cv.height*cw/cv.width)
    cv=cv.resize((cw,ch));cx=W-66-cw;cy=(H-BAND-ch)//2+6
    sh=Image.new('RGBA',(cw+30,ch+30),(0,0,0,0));ImageDraw.Draw(sh).rounded_rectangle((15,15,cw+15,ch+15),10,fill=(0,0,0,40));im.paste(sh,(cx-12,cy-8),sh)
    mk=Image.new('L',(cw,ch),0);ImageDraw.Draw(mk).rounded_rectangle((0,0,cw,ch),10,fill=255);im.paste(cv,(cx,cy),mk)
    xr=cx-50;TW=xr-70
    for ts in(62,56,50,44,40):
        fT=F(ts);TL=wrap(dr,t,fT,TW)
        fA=F(max(26,ts//2));AL=wrap(dr,a,fA,TW) if a else []
        hh=44+20+len(TL)*int(ts*1.45)+14+len(AL)*int(fA.size*1.5)
        if hh<=H-BAND-70:break
    fK=F(30);y=(H-BAND-hh)//2+4
    def put(y,s,f,c):w=dr.textlength(s,font=f,direction='rtl');dr.text((xr-w,y),s,font=f,fill=c,direction='rtl')
    put(y,'من المكتبة',fK,DG);y+=64
    for s in TL:put(y,s,fT,MAR);y+=int(ts*1.45)
    y+=14
    for s in AL:put(y,s,fA,GRAY);y+=int(fA.size*1.5)
    # الشريط السفلي: الختم والاسم، وشارة القسم
    by=H-BAND//2-4;seal=Image.open(S+'/seal-m.webp').convert('RGBA').resize((84,84));im.paste(seal,(W-60-84,by-42),seal)
    fN=F(40);nm='خادم القرآن الكريم';nw=dr.textlength(nm,font=fN,direction='rtl');dr.text((W-60-84-22-nw,by-30),nm,font=fN,fill=CRM,direction='rtl')
    fP=F(28);pl='المكتبة';pw=dr.textlength(pl,font=fP,direction='rtl')+64;dr.rounded_rectangle((56,by-32,56+pw,by+32),32,fill=(255,243,222));dr.text((88,by-22),pl,font=fP,fill=MAR,direction='rtl')
    im.save(f'{S}/s/img/b-{i}.jpg',quality=86,optimize=True);print('b-'+i)
