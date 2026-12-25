# -*- coding: utf-8 -*-
"""ختم الشيخ للمقاسات الصغيرة، من الختم المعتمد نفسه (seal.webp) من غير أي إعادة رسم للكتابة:
قرص الكتابة يكبر كله بنسبة واحدة، والنقش يبقى كما هو، وتُحذف الخطوط والنقط الرفيعة حوله، ثم يُفتَّح الذهب.
python3 seal_small.py <مجلد الموقع>   ← seal-m.webp و seal-s.webp"""
import sys,numpy as np,cv2
from PIL import Image
S=sys.argv[1];im=np.array(Image.open(S+'/seal.webp').convert('RGB')).astype(np.float32)
CX,CY=INNER=(358.5,361.5);OX,OY=(359.5,360.5)
def build(N,mode):
    k=4;W=N*k if N<300 else N*2;c=(W-1)/2;y,x=np.mgrid[0:W,0:W].astype(np.float32);dx,dy=(x-c)/(W/2),(y-c)/(W/2);r=np.hypot(dx,dy)
    if mode=='m':  D,F0,F1,B0,B1=.775,.800,.962,262.,311.   # قرص، ثم النقش
    else:          D,F0,F1=.925,1,1
    s=222./D                                                # نصف قطر الدائرة الذهبية الداخلية 217 تقريبًا
    mx,my=CX+dx*s,CY+dy*s
    if mode=='m':
        q=B0+(r-F0)/(F1-F0)*(B1-B0);f=r>(D+F0)/2;u=np.maximum(r,1e-6)
        mx=np.where(f,OX+dx/u*q,mx);my=np.where(f,OY+dy/u*q,my)
    o=cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC)
    lum=lambda a:a.max(2,keepdims=True)
    # الخلفية سوداء صافية من غير لمعة، والذهب أفتح
    sat=(o.max(2,keepdims=True)-o.min(2,keepdims=True))/np.maximum(o.max(2,keepdims=True),1)
    o=o*np.where(lum(o)<120,np.clip((sat-.14)/.14,0,1),1)      # لمعة الزجاج الرمادية
    v=lum(o)/255;v2=np.clip((v-.11)/.74,0,1)**(.72 if mode=='m' else .62);o=np.clip(o/np.maximum(v*255,1)*v2*255,0,255)
    base=np.array([20,13,10],np.float32);o=np.maximum(o,base)
    ang=np.arctan2(dy,dx)[...,None];g=.5+.5*np.cos(2*(ang+2.2));hi,lo=np.array([255,233,160],np.float32),np.array([176,124,36],np.float32);gold=lo+(hi-lo)*g
    aa=W/2/1.2
    def ring(o,a,b,col):m=np.clip((r-a)*aa+.5,0,1)*np.clip((b-r)*aa+.5,0,1);return o*(1-m[...,None])+col*m[...,None]
    if mode=='m':
        o=ring(o,D-.002,F0+.002,base);o=ring(o,F1,1.0,gold);o=ring(o,D+.004,F0-.004,gold)
    else:
        o=ring(o,.94,1.0,gold)
    al=np.clip((.998-r)*aa+.5,0,1)[...,None]*255
    o=np.concatenate([np.clip(o,0,255)*al/255,al],2);o=cv2.resize(o,(N,N),interpolation=cv2.INTER_AREA)
    a=o[...,3:];o[...,:3]=o[...,:3]*255/np.maximum(a,1);return Image.fromarray(np.clip(o,0,255).astype(np.uint8),'RGBA')
if __name__=='__main__':
    build(440,'m').save(S+'/seal-m.webp',quality=92,method=6);build(192,'s').save(S+'/seal-s.webp',quality=92,method=6)
