# -*- coding: utf-8 -*-
"""زر «غرفة المحاضرات» يفتح Google Meet بضغطة واحدة (طلب د. إسلام، 30 ديسمبر 2026):
على أندرويد رابط intent يفتح التطبيق مباشرة (ومن ليس عنده التطبيق يفتح له الموقع) وبلا target، وعلى غيره الرابط العادي كما هو.
الرابط نفسه يُغيَّر في ACL وحده. وصفحات s/ac-mt تأخذ الدالة نفسها من هنا في share_patch، وشريط البث يأخذ رابط الزر.
python3 _build/meet/meet_patch.py <مجلد الموقع>   (آمن لو اتكرر، داخل finish.sh بعد share_patch وقبل adult_build)"""
import sys
MT="u=>{const m=/Android/i.test(navigator.userAgent)&&u.match(/^https:\\/\\/(meet\\.google\\.com\\/[\\w-]+)/);return m?'intent://'+m[1]+'#Intent;scheme=https;package=com.google.android.apps.tachyon;S.browser_fallback_url='+encodeURIComponent(m[0])+';end':u}"
if __name__=='__main__':
    S=sys.argv[1]
    A=':u}"${k===\'em\'?\'\':\' target="_blank" rel="noopener noreferrer"\'}';B=':mtU(u)}"${k===\'em\'||mtU(u)!==u?\'\':\' target="_blank" rel="noopener noreferrer"\'}'
    for n in ('index','mushaf','riwayat'):
        for l in ('','en','ur'):
            f=(l or 'index') if n=='index' else n+('-'+l if l else '')
            p=f'{S}/{f}.html';t=open(p,encoding='utf-8',newline='').read()
            if '/*mtu*/' in t:
                i=t.index('/*mtu*/');j=t.index('/*mtu1*/',i)+8;t2=t[:i]+f'/*mtu*/const mtU={MT};/*mtu1*/'+t[j:]
            else:
                assert t.count('const ACL=[')==1 and t.count(A)==1,f
                t2=t.replace('const ACL=[',f'/*mtu*/const mtU={MT};/*mtu1*/const ACL=[').replace(A,B)
            if t2!=t:open(p,'w',encoding='utf-8',newline='').write(t2)
    print('meet ok')
