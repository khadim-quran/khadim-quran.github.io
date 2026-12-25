#!/usr/bin/env python3
"""python3 _build/i18n/lessons_patch.py .   بعد kids_i18n.js، وآمن لو اتكرر.
1) «تعلّم دينك» وقصص الأنبياء بالفرنسية والإندونيسية من lessons.json: {النص الإنجليزي: [فرنسي، إندونيسي]}
2) معنى الكلمة بجانب الخط العربي لغير العربي من khat.json: {الكلمة: [إنجليزي، أردو، فرنسي، إندونيسي]}، واسم الحرف باللاتينية"""
import json,re,sys,os
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));F=os.path.join(S,'kids.html');h=open(F,encoding='utf-8').read()
J=lambda f:json.dumps(json.load(open(os.path.join(H,f),encoding='utf-8')),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def rep(a,b,n=1):
    global h
    if b in h:return
    if h.count(a)!=n:sys.exit('!! '+str(h.count(a))+' '+a[:90])
    h=h.replace(a,b)
def block(tag,code,before):
    global h
    p=re.compile(r'/\*'+tag+r'0\*/[\s\S]*?/\*'+tag+r'1\*/\n?');h=p.sub('',h);c=f'/*{tag}0*/{code}/*{tag}1*/\n'
    if h.count(before)!=1:sys.exit('!! '+tag)
    h=h.replace(before,c+before)
block('lx',"const LTX="+J('lessons.json')+",LTK={fr:0,id:1}[LG],TXL=x=>LTK===undefined?x:Array.isArray(x)?x.map(TXL):typeof x==='string'&&LTX[x]?LTX[x][LTK]:x,TSL=x=>!x||LTK===undefined?x:x.replace(', the hadith of Jibril',[', hadith de Jibril',', hadis Jibril'][LTK]).replace('Ibn as-Salah, quoted by Dar al-Ifta, Egypt',['Ibn as-Salah, cité par Dar al-Ifta, Égypte','Ibnu ash-Shalah, dikutip Dar al-Ifta Mesir'][LTK]);","const TRK={en:{")
rep("const x=(TRK[LG]||TRK.en)[d.i]","const x=TXL((TRK[LG]||TRK.en)[d.i])")
rep("c.s=SRC(c.s)})})}","c.s=TSL(SRC(c.s))})})}")
rep("n:d.n[L],q:d.q[L],nv:1","n:TXL(d.n[L]),q:TXL(d.q[L]),nv:1")
rep("t:p[2+L*2],x:p[3+L*2],v:p[1]","t:TXL(p[2+L*2]),x:TXL(p[3+L*2]),v:p[1]")
NM={'ا':'Alif','ب':'Ba','ت':'Ta','ث':'Tha','ج':'Jim','ح':'Ḥa','خ':'Kha','د':'Dal','ذ':'Dhal','ر':'Ra','ز':'Zay','س':'Sin','ش':'Shin','ص':'Ṣad','ض':'Ḍad','ط':'Ṭa','ظ':'Ẓa','ع':'ʿAyn','غ':'Ghayn','ف':'Fa','ق':'Qaf','ك':'Kaf','ل':'Lam','م':'Mim','ن':'Nun','ه':'Ha','و':'Waw','ي':'Ya'}
block('kh',"const KMN="+J('khat.json')+",KLN="+json.dumps(NM,ensure_ascii=False,separators=(',',':'))+",kMt=t=>LG==='ar'||!KMN[t]?'':KMN[t][{en:0,ur:1,fr:2,id:3}[LG]]||KMN[t][0],kMn=t=>{const m=kMt(t);return m?`<span class=\"kmn\" dir=\"auto\">${m}</span>`:''},kLn=l=>LTN&&KLN[l]?`<span class=\"kmn\" dir=\"ltr\">${KLN[l]}</span>`:'';","const KWD=[")
rep(":kGl(x)}${kst(y+i)}</button>`",":kGl(x)+kMn(x)}${kst(y+i)}</button>`")
rep("<h2 class=\"wq\">${o.h}</h2>","<h2 class=\"wq\">${o.h}</h2>${kMn(o.t)}")
rep("<h2 class=\"wq\">${KI.p}</h2>","<h2 class=\"wq\">${KI.p}</h2>${kMn(o.t)}")
rep("n:`${KU.has(l)?","n:`${LTN?KLN[l]+' · ':''}${KU.has(l)?")
rep("${kGl(x.length===1?kIso(x):x)}</button>`).join('')}</div></main>`;let z=1","${kGl(x.length===1?kIso(x):x)}${kMn(x)}${kLn(x)}</button>`).join('')}</div></main>`;let z=1")
rep("&nbsp; / &nbsp; / &nbsp;</span></p>","&nbsp; / &nbsp; / &nbsp;</span></p>${kMn(t)}${kLn(t)}")
_q=[m.start() for m in re.finditer('e\\.g\\. محمد',h)]
if len(_q)==3:h=h[:_q[1]]+'ex.'+h[_q[1]+4:_q[2]]+'mis.'+h[_q[2]+4:]
if '.kmn{' not in h:h=h.replace('</style></head>','.kmn{display:block;text-align:center;font-size:17px;line-height:1.3;font-weight:600;color:#1f5f4a}.kdr>.kmn{margin:0 auto 8px;padding:4px 16px;width:max-content;max-width:100%;font-size:20px;background:#e6f4ec;border-radius:999px}.kpp .kmn{font-size:16px;color:#333;margin:2mm 0}</style></head>',1)
open(F,'w',encoding='utf-8').write(h);print('lessons + khat: ok')
