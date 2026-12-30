# -*- coding: utf-8 -*-
"""درس «باب الاستفهام المكرر» التفاعلي في «الكتب» (القراءات المتواترة).
python3 _build/books/istifham/build.py <مجلد الموقع>   →  books/istifham.html
المادة العلمية كلها من doc.json، وهو مستخرج بـ extract.py من ملف Word النهائي المعتمد من الشيخ (25 ديسمبر 2026)،
بنفس الألوان: الهمزات والقراء ورموزهم بالأحمر الفاتح، وأسماء القراء بالعريض، وما زادته الطيبة بلون الطيبة.
العناوين الصغيرة والأسئلة من نص الكتاب فقط، بلا إضافة حكم من خارجه."""
import sys, os, re, json, html, random
S = sys.argv[1] if len(sys.argv) > 1 else '.'
D = os.path.dirname(os.path.abspath(__file__))
DOC = json.load(open(D + '/doc.json', encoding='utf-8'))
B, FN = DOC['body'], DOC['fn']
QF = 'KFGQPC HAFS Uthmanic Script'

# ───────────── تحويل نص الكتاب (runs) إلى HTML بنفس ألوانه ─────────────
def cls_of(t, col, b, font):
    c = []
    if font == QF: c.append('q')
    col = (col or '').upper()
    if col in ('E53935', 'E53936'): c.append('r')
    elif col == '8A5D12': c.append('ty')
    elif col == '7B1E2B': c.append('pS')
    elif col == '1B6B3A': c.append('pD')
    elif col == '173E76': c.append('nv')
    elif col == 'B8892B': c.append('gd')
    if b and font != QF and not re.fullmatch(r'[\s.…،]*', t): c.append('b')
    return ' '.join(c)

def rh(runs, drop_fn=True, strip_num=False):
    out, fns, cur, buf = [], [], None, ''
    rs = list(runs)
    if strip_num and rs and re.fullmatch(r'\s*\d+-\s*', rs[0][0]): rs = rs[1:]
    for t, col, b, font in rs:
        m = re.fullmatch(r'\[\^(\d+)\]', t)
        if m: fns.append(m.group(1)); continue
        c = cls_of(t, col, b, font)
        if c == cur: buf += t
        else:
            if buf: out.append((cur, buf))
            cur, buf = c, t
    if buf: out.append((cur, buf))
    s = ''.join(('<span class="%s">%s</span>' % (c, html.escape(t, False)) if c else html.escape(t, False)) for c, t in out)
    return s.strip(), fns

def ptxt(i): return ''.join(r[0] for r in B[i]['p'])
def P(i, **k): return rh(B[i]['p'], **k)

# الثلاث نقط بين الشطرين (نقطة فوق نقطتين) مرسومة SVG، فتظهر بنفس الشكل على كل جهاز وكل خط
DOTS = '<svg viewBox="0 0 12 11" aria-hidden="true"><circle cx="6" cy="2.3" r="2"/><circle cx="2.4" cy="8.6" r="2"/><circle cx="9.6" cy="8.6" r="2"/></svg>'
TRI = '<span class="tri" aria-hidden="true">' + DOTS + '</span>'
TRIS = '<span class="tri sm" aria-hidden="true">' + DOTS + '</span>'
def verse_rows(rows, foot=False):
    h = []
    for row in rows:
        num = rh(row[0][0])[0] if row[0] else ''
        h1 = rh(row[1][0])[0] if row[1] else ''
        h2 = rh(row[3][0])[0] if len(row) > 3 and row[3] else ''
        h.append(('<div class="vs"><span class="vn">%s</span><span class="h1">%s</span>' + TRI + '<span class="h2">%s</span></div>') % (num, h1, h2))
    return '<div class="verses%s">' % (' ft' if foot else '') + ''.join(h) + '</div>'

def fn_html(n):
    out = []
    for blk in FN[str(n)]:
        if 'p' in blk: out.append('<p>%s</p>' % rh(blk['p'])[0])
        else: out.append(verse_rows(blk['t'], True))
    return ''.join(out)

def fn_plain(n): return ' '.join(''.join(r[0] for r in blk['p']) for blk in FN[str(n)] if 'p' in blk)

# أسماء القراء في نصوص الدرس الجديدة (العناوين والأسئلة): بالعريض والأحمر الفاتح مثل الكتاب
NAMES = ['خلف العاشر', 'ابن ذكوان', 'ابن كثير', 'ابن عامر', 'أبو عمرو', 'أبو جعفر', 'قالون', 'ورش', 'هشام', 'عاصم', 'شعبة', 'حفص', 'حمزة', 'الكسائي', 'يعقوب', 'رويس', 'روح', 'نافع']
AL = r'\u0621-\u065F\u066E-\u06D3'  # حروف عربية وحركات (بلا علامات الترقيم كالفاصلة)
NRE = re.compile(r'(?<![\w' + AL + r'])(' + '|'.join(NAMES) + r')(?![' + AL + r'])')
def N(s): return NRE.sub(r'<span class="r b">\1</span>', s)
NF_RE = re.compile(r'(?<![' + AL + r'])(و?)(نافعًا|حفصًا|أبا جعفر|ابن عامر|ابن كثير|الكسائي|يعقوب)(?![' + AL + r'])')
def NF(s): return NF_RE.sub(r'\1<span class="r b">\2</span>', s)  # أسماء القراء في «كلٌّ على أصله إلا …» بالأحمر الفاتح العريض
def VT(i, r, c): return ''.join(z[0] for z in B[i]['t'][r][c][0]).strip()  # نص شطر من جدول أبيات في الكتاب
W44 = [r[0].strip() for r in B[44]['p'] if r[3] == QF or re.search('[\u064B-\u0652]', r[0])]  # ألفاظ «نحو:» من الكتاب
def Q(s): return '<span class="q">%s</span>' % s  # نص قرآني منقول من الكتاب

# ───────────── بيانات المواضع من الكتاب نفسه ─────────────
CIT6 = ['[الرعد: ٥]', '[الإسراء: ٤٩]', '[الإسراء: ٩٨]', '[المؤمنون: ٨٢]', '[السجدة: ١٠]', '[الصافات: ٥٣]']
PLACES = [  # key, الاسم في الدرس, فقرات «مذاهبهم إجمالًا», فقرات «تفصيلًا», فقرة الصيغة
    dict(k='six', n='المواضع الستة', ij=range(89, 92), tf=range(94, 103), pat=93),
    dict(k='naml', n='موضع سورة النمل', ij=range(112, 115), tf=range(117, 124), pat=116, cit='[النمل: ٦٧]'),
    dict(k='ank', n='موضع سورة العنكبوت', ij=range(127, 129), tf=range(131, 137), pat=130, cit='[العنكبوت: ٢٨–٢٩]'),
    dict(k='saf', n='الموضع الأول من سورة الصافات', ij=range(140, 143), tf=range(145, 153), pat=144, cit='[الصافات: ١٦]'),
    dict(k='waq', n='موضع سورة الواقعة', ij=range(156, 158), tf=range(160, 167), pat=159, cit='[الواقعة: ٤٧]'),
    dict(k='naz', n='موضع سورة النازعات', ij=range(170, 173), tf=range(175, 183), pat=174, cit='[النازعات: ١٠–١١]'),
]
def parse_tf(i):
    rs = B[i]['p']
    names = [r[0] for r in rs if (r[1] or '').upper() == 'E53935' and r[2] and r[3] != QF and r[0].strip()]
    a = next(k for k, r in enumerate(rs) if r[0].startswith('﴿'))
    z = max(k for k, r in enumerate(rs) if '﴾' in r[0])
    form = rh(rs[a:z + 1])[0]
    tail = re.sub(r'^(<span class="ty">)?\s*،\s*', r'\1', rh(rs[z + 1:])[0]).strip()
    tail = re.sub(r'<span class="[^"]*"></span>', '', tail)
    if not re.sub(r'<[^>]+>', '', tail).strip(' .،'): tail = ''
    return dict(names=names, form=form, tail=tail, line=rh(rs, strip_num=True)[0])
def parse_ij(i):
    t = ptxt(i)
    t = re.sub(r'^\d+-\s*', '', t).strip(' .')
    rule, who = t.split(':', 1)
    return dict(rule=rule.strip(), who=[w.strip(' .') for w in who.split('،')], line=rh(B[i]['p'], strip_num=True)[0])
for p in PLACES:
    p['tfd'] = [parse_tf(i) for i in p['tf']]
    p['ijd'] = [parse_ij(i) for i in p['ij']]
    p['patd'] = P(p['pat'])[0]
FIVE_FN = {'naml': (7, 8), 'ank': (9, 10), 'saf': (11, 12), 'waq': (13, 14), 'naz': (15, 16)}

# الجدول الجامع
T = B[185]['t']
TCOL = [''.join(r[0] for r in c[0]) for c in T[0]]
TAB = []
for row in T[1:]:
    cells = [''.join(r[0] for r in c[0]).strip() if c else '' for c in row]
    TAB.append(cells)
def tval(row, j):
    v = row[j]
    return row[1] if v in ('...', '…', '') else v
SYM = {'س ← خ': 'استفهام في الأول وإخبار في الثاني', 'خ ← س': 'إخبار في الأول واستفهام في الثاني', 'س ← س': 'استفهام في الموضعين', 'س ← خ ن': 'استفهام في الأول وإخبار في الثاني مع زيادة نون'}

# رموز التمثيل
RUMUZ = []
for row in B[41]['t'][1:]:
    RUMUZ.append(dict(n=rh(row[0][0])[0], nt=''.join(r[0] for r in row[0][0]), ex=rh(row[1][0])[0], mk=''.join(r[0] for r in row[2][0])))

# الأبيات
def verses_of(i, poem):
    res = []
    for row in B[i]['t']:
        num = ''.join(r[0] for r in row[0][0])
        h1 = rh(row[1][0])[0]; h2 = rh(row[3][0])[0]
        t1 = ''.join(r[0] for r in row[1][0]); t2 = ''.join(r[0] for r in row[3][0])
        res.append(dict(p=poem, n=num, h1=h1, h2=h2, full=('..' not in t1 and '..' not in t2)))
    return res
PN = {'S': 'الشاطبية', 'D': 'الدرة', 'T': 'الطيبة'}
V_BAB = verses_of(47, 'S') + verses_of(49, 'D') + verses_of(51, 'T')
V_ANX = verses_of(192, 'S') + verses_of(195, 'D') + verses_of(198, 'T')

# ───────────── الأسئلة ─────────────
TF = ['صحيح', 'خطأ']
def mq(q, o, a, w='', multi=False, pr=1):
    return dict(q=q, o=o, a=a if isinstance(a, list) else [a], m=multi, w=w, p=pr)
def tfq(q, ok, w=''): return mq(q, TF, 0 if ok else 1, w)

def place_auto(p, cit_cycle=None, pr=0):
    qs = []
    forms = [d['form'] for d in p['tfd']]
    k = 0
    for d in p['tfd']:
        for nm in d['names']:
            where = p['n'] if not cit_cycle else 'موضع %s' % cit_cycle[k % len(cit_cycle)]; k += 1
            others = [f for f in forms if f != d['form']]
            random.shuffle(others)
            opts = [d['form']] + others[:3]
            qs.append(mq('كيف قرأ %s %s؟' % (N(nm), where), opts, 0, 'من الكتاب: قرأ ' + d['line'], pr=pr))
        groups = ['، '.join(x['names']) for x in p['tfd']]
        g = '، '.join(d['names'])
        others = [x for x in groups if x != g]; random.shuffle(others)
        where = p['n'] if not cit_cycle else 'موضع %s' % cit_cycle[k % len(cit_cycle)]
        qs.append(mq('من قرأ %s هكذا: %s؟' % (where, d['form']), [N(g)] + [N(x) for x in others[:3]], 0, 'من الكتاب: قرأ ' + d['line'], pr=pr))
    for d in p['ijd']:
        groups = ['، '.join(x['who']) for x in p['ijd']]
        g = '، '.join(d['who'])
        opts = [N(g)] + [N(x) for x in groups if x != g]
        qs.append(mq('%s: من قرأ بـ«%s»؟' % ({'six': 'في المواضع الستة'}.get(p['k'], 'في ' + p['n']), d['rule']), opts, 0, 'من الكتاب: ' + d['line'], pr=1))
    return qs

def table_auto():
    qs = []
    opts = list(SYM)
    for row in TAB:
        for j in range(2, len(TCOL)):
            v = tval(row, j)
            if v not in SYM: continue
            o = ['%s: %s' % (s, SYM[s]) for s in opts]
            qs.append(mq('في الجدول الجامع: ما مذهب %s في %s؟' % (N(row[0]), TCOL[j]), o, opts.index(v),
                         '%s: %s (%s).' % (TCOL[j], v, SYM[v]) + (' وهذا أصله.' if row[j] in ('...', '…') else ' وهذا ما خرج فيه عن أصله.'), pr=0))
    return qs

def verse_auto(vs, pr=0):
    qs = []
    full = [v for v in vs if v['full']]
    for v in full:
        same = [x['h2'] for x in full if x['p'] == v['p'] and x is not v]
        random.shuffle(same)
        if len(same) < 2: continue
        qs.append(mq(('أكمل البيت من %s (%s):<div class="qv">%s ' + TRIS + ' ……</div>') % (PN[v['p']], v['n'].strip('()'), v['h1']),
                     ['<span class="vt">%s</span>' % x for x in [v['h2']] + same[:3]], 0, ('%s %s: <span class="vt">%s</span> ' + TRIS + ' <span class="vt">%s</span>') % (PN[v['p']], v['n'], v['h1'], v['h2']), pr=pr))
    return qs

random.seed(7)
R6 = '، '.join  # helper

U = []  # الأجزاء
def unit(t, s, items, quiz, n=6):
    U.append(dict(t=t, s=s, items=items, quiz=quiz, n=n))

# ── عناصر العرض (HTML جاهز) ──
def H(t): return '<h3 class="ch">%s</h3>' % t
def C(*parts, cls=''): return '<section class="card %s">%s</section>' % (cls, ''.join(parts))
def para(i, cls='tx'): return '<p class="%s">%s</p>' % (cls, P(i)[0])
def note(n, title='تنبيه', open_=True):
    return '<details class="fn"%s><summary>%s</summary>%s</details>' % (' open' if open_ else '', title, fn_html(n))
def keybox(t): return '<div class="key"><b>للحفظ</b>%s</div>' % t
def tafsil(p):
    h = ['<div class="pat">%s</div>' % p['patd']]
    for d in p['tfd']:
        h.append('<div class="tl"><div class="who">قرأ %s هكذا:</div><div class="frm">%s</div>%s</div>' % (
            '، '.join('<span class="r b">%s</span>' % n for n in d['names']), d['form'],
            ('<div class="tyl">%s</div>' % d['tail']) if d['tail'] else ''))
    return '<div class="tafsil">%s</div>' % ''.join(h)
def ijmal(p):
    sym = {'الاستفهام في الأول والإخبار في الثاني': 'س ← خ', 'الإخبار في الأول والاستفهام في الثاني': 'خ ← س', 'الاستفهام في الموضعين': 'س ← س', 'الاستفهام في الأول والإخبار في الثاني مع زيادة نون': 'س ← خ ن'}
    h = []
    for d in p['ijd']:
        h.append('<div class="ij"><span class="sym">%s</span><div><div class="rule">%s</div><div class="who">%s</div></div></div>' % (
            sym.get(d['rule'], ''), d['rule'], '، '.join('<span class="r b">%s</span>' % w for w in d['who'])))
    return '<div class="ijs">%s</div>' % ''.join(h)
def ayah_list(idxs, tags=None):
    h = []
    for k, i in enumerate(idxs):
        t = P(i, strip_num=True)[0]
        tag = ('<span class="tag %s">%s</span>' % tags[k]) if tags else ''
        h.append('<li><span class="no">%d</span><div>%s%s</div></li>' % (k + 1, t, tag))
    return '<ol class="ayl">%s</ol>' % ''.join(h)

# ── الجزء 0: مدخل ──
ABOUT = ('<p class="tx">هذا الدرس هو كتاب <b>«باب الاستفهام المكرر من الشاطبية والدرة والطيبة»</b> للشيخ مصطفى فتحي صقر، بنصه المعتمد، '
         'مقسَّمًا إلى أجزاء صغيرة تُقرأ واحدًا بعد واحد، لييسر على طالب العلم فهمَ الباب وحفظه واسترجاعه.</p>'
         '<ul class="how"><li><b>المادة العلمية:</b> بنص الكتاب وألوانه، تحت عناوين قصيرة: الآية، ومذاهب القراء إجمالًا وتفصيلًا، والدليل من الأبيات.</li>'
         '<li><b>الأسئلة:</b> في آخر كل جزء، وتُشرح الإجابة من الكتاب نفسه.</li>'
         '<li><b>أدوات الحفظ:</b> «قارئ وموضع» لترى قراءة أي قارئ في المواضع كلها، و«بطاقات الحفظ» للأبيات والمواضع، والجدول الجامع.</li>'
         '<li><b>الاختبار الشامل:</b> على المواضع الأحد عشر كلها، وتُحفظ نتيجتك وتقدمك على جهازك.</li></ul>')
BIO = B[31]['t'][0][0]
bio_lines = ''.join('<div>%s</div>' % rh(p)[0] for p in BIO)
# مسمى الشيخ بنصه الجديد (30 ديسمبر 2026). ملف الكتاب PDF يبقى كما اعتمده
for _a, _b in (('مدرس القراءات وعلومها بالأزهر الشريف', 'مُدرّس القراءات وعلومها بالأزهر الشريف'), ('ومقرئ القراءات العشر الصغرى والكبرى', 'ومُقرئ القراءات العشر من طريقي الشاطبية والدُّرَّة وطيبة النشر')):
    assert _a in bio_lines, _a
    bio_lines = bio_lines.replace(_a, _b)
unit('مدخل إلى الكتاب', 'ما في الدرس، ومقدمة الشيخ، وترتيب الكتاب', [
    C(H('ماذا في هذا الدرس؟'), ABOUT),
    C(H('مقدمة الكتاب'), '<div class="basm q">%s</div>' % P(34)[0], para(35)),
    C(H('ترتيب الكتاب'), para(37, 'tx bl'), para(38, 'tx bl'), para(39, 'tx bl')),
    C(H('التعريف بالشيخ'), '<div class="bio"><a href="../index.html" aria-label="خادم القرآن الكريم"><img src="../seal-m.webp" alt="" width="96" height="96"></a><div>%s<div><a class="nv b" href="../index.html">موقع خادم القرآن الكريم</a></div></div></div>' % bio_lines),
], [
    tfq('لا خلاف بين الصغرى (الشاطبية والدرة) والكبرى (الطيبة) في الباب، إلا في %s.' % N('هشام'), True, 'من «ترتيب الكتاب»: ' + P(38)[0]),
    mq('ما يقرأ به %s من طريق الشاطبية في الباب؟' % N('هشام'), ['الإدخال قولًا واحدًا', 'الإدخال وعدمه', 'عدم الإدخال قولًا واحدًا'], 0, 'من الكتاب: ' + P(80)[0]),
    mq('وما له من طريق الطيبة؟', ['الإدخال وعدمه', 'الإدخال قولًا واحدًا', 'التسهيل قولًا واحدًا'], 0, 'من الكتاب: ' + P(80)[0]),
    mq('ماذا يجمع الملحق في آخر الكتاب؟', ['باب الهمزتين من كلمة كاملًا من المنظومات الثلاث مرقم الأبيات', 'شرح الأبيات كلها', 'تراجم القراء'], 0, P(39)[0]),
], n=4)

# ── الجزء 1: رموز التمثيل ──
rz = ''.join('<div class="rz"><div class="ex">%s</div><div><b class="nv">%s</b><small>%s</small></div></div>' % (r['ex'], r['nt'], r['mk']) for r in RUMUZ)
rq = []
for r in RUMUZ:
    o = [x['nt'] for x in RUMUZ]
    rq.append(mq('هذه الصورة %s تمثّل أي وجه؟' % r['ex'], o, o.index(r['nt']), '%s: %s.' % (r['nt'], r['mk'])))
    o2 = [x['mk'] for x in RUMUZ]
    rq.append(mq('ما علامة «%s» في «مذاهبهم تفصيلًا»؟' % r['nt'], o2, o2.index(r['mk']), '%s %s: %s.' % (r['nt'], r['ex'], r['mk']), pr=0))
unit('مفاتيح القراءة', 'رموز التمثيل في «مذاهبهم تفصيلًا»: اعرفها أولًا لتقرأ الصور كلها', [
    C(H('ستة رموز تقرأ بها كل صور الباب'), '<p class="tx mute">كل صورة في «مذاهبهم تفصيلًا» مكتوبة بأحد هذه الرموز، والهمزة التي عليها الحكم بالأحمر الفاتح.</p><div class="rzs">%s</div>' % rz),
], rq, n=6)

# ── الجزء 2: التعريف ──
unit('تعريف الباب', 'ما الاستفهام المكرر؟ وأين وضعه الإمامان؟', [
    C(H('التعريف'), para(43), '<p class="tx">%s</p>' % P(44)[0],
      keybox('<ul><li>22 كلمة</li><li>في 11 موضعًا</li><li>في 9 سور</li><li>ولم يقرأ أحدٌ بالإخبار في الموضعين معًا</li></ul>'), note(2)),
    C(H('لماذا اختلف ترتيب الإمامين؟'), note(1, 'تنبيه: سبب اختلاف الإمامين في ترتيب البابين')),
], [
    mq('كم كلمةً في الاستفهام المكرر في القرآن الكريم؟', ['22', '11', '9', '20'], 0, fn_plain(2)),
    mq('في كم موضعًا جاء الاستفهام المكرر؟', ['11', '9', '22', '6'], 0, fn_plain(2)),
    mq('في كم سورة؟', ['9', '11', '7', '10'], 0, fn_plain(2)),
    tfq('قرأ بعض القراء بالإخبار في الموضعين معًا.', False, fn_plain(2)),
    mq('إلى أين أخّر الإمام الشاطبي باب الاستفهام المكرر؟', ['إلى فرش سورة الرعد', 'إلى آخر الأصول', 'إلى فرش سورة الإسراء', 'إلى باب الهمزتين من كلمة'], 0, fn_plain(1)),
    mq('لماذا أخّره الشاطبي إلى سورة الرعد؟', ['لأن أول مواضع الاستفهام المكرر في القرآن الكريم في سورة الرعد', 'لأن الخلاف فيه في سورة الرعد وحدها', 'لأنه من الفرش لا من الأصول عنده دائمًا'], 0, fn_plain(1)),
    mq('أين قدّمه الإمام ابن الجزري؟', ['في الأصول عند باب الهمزتين من كلمة', 'في فرش سورة الرعد', 'في آخر الكتاب'], 0, fn_plain(1)),
    tfq('الاختلاف بين الإمامين في ترتيب الباب اختلافٌ في منهج الترتيب والتبويب، لا في أصل المسألة.', True, fn_plain(1)),
    mq('الاستفهام المكرر هو كل موضع تكرر فيه لفظ الاستفهام على التعاقب في …', ['آية واحدة أو كلام واحد', 'سورة واحدة', 'آيتين متباعدتين'], 0, P(43)[0]),
], n=7)

# ── الجزء 3: أدلة الباب ──
unit('أدلة الباب', 'أبيات الباب من الشاطبية والدرة والطيبة', [
    C(H('من الشاطبية (789–793)'), '<p class="tx sm">%s</p>' % P(46)[0], verse_rows(B[47]['t'])),
    C(H('من الدرة (25–26)'), '<p class="tx sm">%s</p>' % P(48)[0], verse_rows(B[49]['t'])),
    C(H('من الطيبة (185–189)'), '<p class="tx sm">%s</p>' % P(50)[0], verse_rows(B[51]['t'])),
], verse_auto(V_BAB, pr=1) + [
    mq('بيت «%s» رقمه في الشاطبية:' % VT(47, 1, 1), ['790', '789', '792', '793'], 0, 'الشاطبية (790).'),
    mq('بيت «%s» من:' % VT(47, 3, 3), ['الشاطبية (792)', 'الدرة (26)', 'الطيبة (186)'], 0, 'الشاطبية (792).'),
    mq('أول أبيات الباب في الدرة:', ['(25) ' + VT(49, 0, 1), '(26) ' + VT(49, 1, 1), '(23) ' + VT(73, 0, 1)], 0, 'الدرة (25).'),
    mq('أبيات الباب من طيبة النشر:', ['185–189', '175–191', '789–793', '183–201'], 0, 'الطيبة (185–189).'),
], n=7)

# ── الجزء 4: حصر المواضع ──
six_i, five_i = [53, 54, 55, 56, 59, 61], [57, 58, 60, 62, 63]
tags = [('s6', 'من الستة') if i in six_i else ('s5', 'من الخمسة') for i in range(53, 64)]
unit('حصر المواضع الأحد عشر', 'المواضع كلها بترتيب المصحف', [
    C(H('أحد عشر موضعًا في القرآن الكريم'), note(3), ayah_list(range(53, 64), tags)),
    C(H('قسمة المواضع'), keybox('<ul><li><b>الستة</b> (لم يخرج فيها أحد عن أصله): [الرعد: ٥]، [الإسراء: ٤٩]، [الإسراء: ٩٨]، [المؤمنون: ٨٢]، [السجدة: ١٠]، [الصافات: ٥٣].</li><li><b>الخمسة</b> (خالف فيها بعض القراء أصولهم): [النمل: ٦٧]، [العنكبوت: ٢٨–٢٩]، [الصافات: ١٦]، [الواقعة: ٤٧]، [النازعات: ١٠–١١].</li></ul>')),
], [
    mq('أول مواضع الاستفهام المكرر في القرآن الكريم:', ['[الرعد: ٥]', '[الإسراء: ٤٩]', '[المؤمنون: ٨٢]', '[النمل: ٦٧]'], 0, fn_plain(1)),
    mq('كم موضعًا منه في سورة الإسراء؟', ['2', '1', '3'], 0, '[الإسراء: ٤٩] و[الإسراء: ٩٨].'),
    mq('كم موضعًا منه في سورة الصافات؟', ['2', '1', '3'], 0, '[الصافات (الأول): ١٦] و[الصافات (الثاني): ٥٣].'),
    mq('الموضع الذي تكرر فيه %s:' % Q('﴿%s﴾' % W44[4]), ['[العنكبوت: ٢٨–٢٩]', '[النمل: ٦٧]', '[الواقعة: ٤٧]', '[الرعد: ٥]'], 0, P(58, strip_num=True)[0]),
    mq('الموضع الذي جاء فيه %s أولًا ثم %s:' % (Q('﴿%s﴾' % W44[2]), Q('﴿%s﴾' % W44[3])), ['[النازعات: ١٠–١١]', '[السجدة: ١٠]', '[الواقعة: ٤٧]', '[الصافات: ١٦]'], 0, P(63, strip_num=True)[0]),
    tfq('الموضع الثاني من سورة الصافات [الصافات: ٥٣] من المواضع الخمسة.', False, 'هو من المواضع الستة التي لم يخرج فيها أحد عن أصله، والأول [الصافات: ١٦] من الخمسة.'),
    mq('اختر المواضع الخمسة التي خالف فيها بعض القراء أصولهم:', ['[النمل: ٦٧]', '[العنكبوت: ٢٨–٢٩]', '[الصافات: ١٦]', '[الواقعة: ٤٧]', '[النازعات: ١٠–١١]', '[الرعد: ٥]', '[السجدة: ١٠]', '[الصافات: ٥٣]'], [0, 1, 2, 3, 4], 'الخمسة: النمل، العنكبوت، أول الصافات، الواقعة، النازعات.', multi=True),
    tfq('مواضع الاستفهام المكرر الأحد عشر على قسمين: قسم متفق عليه، وقسم مختلف فيه.', True, fn_plain(3)),
], n=7)

# ── الجزء 5: أصول الهمزتين ──
unit('أصول القراء في الهمزتين من كلمة', 'خمسة مذاهب يُبنى عليها الباب كله', [
    C(H('مذاهبهم في الهمزتين من كلمة'), *[para(i, 'tx li') for i in range(65, 70)], note(4), note(5)),
    C(H('أدلة هذه الأصول'), '<p class="tx sm">قال الإمام الشاطبي رحمه الله:</p>', verse_rows(B[71]['t']),
      '<p class="tx sm">%s</p>' % P(72)[0], verse_rows(B[73]['t']), '<p class="tx sm">%s</p>' % P(74)[0], verse_rows(B[75]['t'])),
], [
    mq('من قرأ بتسهيل الثانية مع الإدخال؟', [N('قالون، أبو جعفر'), N('ورش، ابن كثير، رويس'), N('ابن ذكوان، عاصم'), N('هشام')], 0, P(65)[0]),
    mq('من قرأ بتسهيل الثانية بدون إدخال؟', [N('ورش، ابن كثير، رويس'), N('قالون، أبو جعفر'), N('حمزة، الكسائي'), N('أبو عمرو')], 0, P(66)[0]),
    mq('مذهب %s قبل المضمومة:' % N('أبو عمرو').replace('أبو', 'أبي'), ['التسهيل مع الإدخال وعدمه', 'التسهيل مع الإدخال فقط', 'التحقيق بدون إدخال'], 0, P(67)[0]),
    mq('مذهب %s قبل المفتوحة:' % N('هشام'), ['التسهيل والتحقيق وكلاهما مع الإدخال', 'التحقيق بدون إدخال', 'التسهيل بدون إدخال'], 0, P(68)[0]),
    mq('اختر من قرأ بالتحقيق بدون إدخال:', [N(x) for x in ['ابن ذكوان', 'عاصم', 'حمزة', 'الكسائي', 'روح', 'خلف العاشر', 'رويس', 'هشام']], [0, 1, 2, 3, 4, 5], P(69)[0], multi=True),
    tfq('قرأ %s بالإدخال وعدمه في قوله تعالى %s [الزخرف: ١٩].' % (N('قالون'), Q('﴿أَٰٓ ۬شۡهِدُواْ﴾')), True, fn_plain(4)),
    tfq('يزاد لـ%s في المفتوحة إبدالها ألفًا.' % N('ورش'), True, fn_plain(5)),
], n=6)

# ── الجزء 6: أصول الباب ──
p6 = PLACES[0]
unit('أصول القراء في الاستفهام المكرر', 'ثلاثة مذاهب: احفظها جيدًا، فكل ما بعدها مبنيٌّ عليها', [
    C(H('ثلاثة مذاهب'), ijmal(dict(ijd=[parse_ij(i) for i in range(77, 80)])),
      keybox('«س» استفهام، و«خ» إخبار، والسهم من الموضع الأول إلى الثاني (كما في الجدول الجامع آخر الكتاب).')),
    C(H('تنبيه في التحقيق والتسهيل'), '<div class="nbox">%s</div>' % P(80)[0], note(6, 'أدلة باب الاستفهام المكرر')),
], [
    mq('من أصله الاستفهام في الأول والإخبار في الثاني؟', [N('نافع، الكسائي، يعقوب'), N('ابن عامر، أبو جعفر'), N('ابن كثير، أبو عمرو، عاصم، حمزة، خلف العاشر')], 0, P(77)[0]),
    mq('من أصله الإخبار في الأول والاستفهام في الثاني؟', [N('ابن عامر، أبو جعفر'), N('نافع، الكسائي، يعقوب'), N('ابن كثير، أبو عمرو، عاصم، حمزة، خلف العاشر')], 0, P(78)[0]),
    mq('اختر من أصله الاستفهام في الموضعين:', [N(x) for x in ['ابن كثير', 'أبو عمرو', 'عاصم', 'حمزة', 'خلف العاشر', 'نافع', 'ابن عامر', 'يعقوب']], [0, 1, 2, 3, 4], P(79)[0], multi=True),
    tfq('المستفهمون في الموضعين أو أحدهما على أصولهم في التحقيق والتسهيل، والإدخال وعدمه.', True, P(80)[0]),
    tfq('%s له من طريق الشاطبية الإدخال وعدمه.' % N('هشام'), False, P(80)[0]),
    mq('دليل %s من الطيبة في الإدخال وعدمه:' % N('هشام'), ['الطيبة (190)', 'الطيبة (185)', 'الشاطبية (793)', 'الدرة (26)'], 0, fn_plain(6)),
    mq('%s أصله في الباب:' % N('أبو جعفر'), ['الإخبار في الأول والاستفهام في الثاني', 'الاستفهام في الأول والإخبار في الثاني', 'الاستفهام في الموضعين'], 0, P(78)[0]),
    mq('%s أصله في الباب:' % N('يعقوب'), ['الاستفهام في الأول والإخبار في الثاني', 'الإخبار في الأول والاستفهام في الثاني', 'الاستفهام في الموضعين'], 0, P(77)[0]),
], n=7)

# ── الجزء 7: المواضع الستة ──
unit('المواضع الستة', 'لم يخرج فيها أحد من القراء العشرة عن أصله', [
    C(H('المواضع الستة'), ayah_list(six_i)),
    C(H('مذاهبهم في المواضع الستة إجمالًا'), ijmal(p6)),
    C(H('مذاهبهم في المواضع الستة تفصيلًا'), tafsil(p6)),
], place_auto(p6, CIT6), n=8)

# ── الأجزاء 8–12: المواضع الخمسة ──
AY = {'naml': 110, 'ank': 125, 'saf': 138, 'waq': 154, 'naz': 168}
TITLE = {'naml': ('موضع سورة النمل', 'أولًا من الخمسة'), 'ank': ('موضع سورة العنكبوت', 'ثانيًا من الخمسة'), 'saf': ('الموضع الأول من سورة الصافات', 'ثالثًا من الخمسة'),
         'waq': ('موضع سورة الواقعة', 'رابعًا من الخمسة'), 'naz': ('موضع سورة النازعات', 'خامسًا من الخمسة')}
EXTRA = {
    'naml': [mq('من زاد نونًا في موضع النمل %s؟' % Q('﴿إِنَّنَا﴾'), [N('ابن عامر، الكسائي'), N('نافع، أبو جعفر'), N('حمزة، خلف العاشر'), N('يعقوب')], 0, P(113, strip_num=True)[0]),
             mq('من خرج عن أصله في موضع النمل؟', [N('نافع، ابن عامر، يعقوب'), N('نافع، ابن كثير، حفص'), N('ابن عامر، أبو جعفر'), N('أبو جعفر وحده')], 0, fn_plain(7))],
    'ank': [mq('من خرج عن أصله في موضع العنكبوت؟', [N('نافع، ابن كثير، حفص، الكسائي، يعقوب'), N('نافع، ابن عامر، يعقوب'), N('ابن عامر، أبو جعفر'), N('أبو جعفر')], 0, fn_plain(9)),
            tfq('في موضع العنكبوت افترق راويا %s: %s أخبر في الأول، و%s استفهم في الموضعين.' % (N('عاصم'), N('حفص'), N('شعبة')), True, P(127, strip_num=True)[0] + ' / ' + P(128, strip_num=True)[0])],
    'saf': [mq('من خرج عن أصله في الموضع الأول من الصافات؟', [N('أبو جعفر'), N('ابن عامر'), N('نافع'), N('يعقوب')], 0, fn_plain(11))],
    'waq': [mq('من خرج عن أصله في موضع الواقعة؟', [N('ابن عامر، أبو جعفر'), N('أبو جعفر'), N('نافع، يعقوب'), N('ابن عامر')], 0, fn_plain(13))],
    'naz': [mq('من خرج عن أصله في موضع النازعات؟', [N('ابن عامر'), N('أبو جعفر'), N('نافع، ابن عامر'), N('الكسائي')], 0, fn_plain(15))],
}
for p in PLACES[1:]:
    a, e = FIVE_FN[p['k']]
    unit(TITLE[p['k']][0], TITLE[p['k']][1], [
        C(H('الآية'), para(AY[p['k']], 'tx ay')),
        C(H('من خالف أصله هنا؟'), '<div class="nbox big">%s</div>' % NF(fn_html(a))),
        C(H('مذاهبهم إجمالًا'), ijmal(p), note(e, 'موضع الشاهد من الشاطبية والدرة والطيبة', False)),
        C(H('مذاهبهم تفصيلًا'), tafsil(p)),
    ], EXTRA[p['k']] + place_auto(p), n=8)

# ── الجزء 13: الجدول الجامع ──
def table_html():
    h = ['<div class="tw"><table class="tj"><thead><tr>%s</tr></thead><tbody>' % ''.join('<th>%s</th>' % c for c in TCOL)]
    for row in TAB:
        cells = []
        for j, v in enumerate(row):
            if j == 0: cells.append('<th class="r b">%s</th>' % v)
            elif j == 1: cells.append('<td class="as">%s</td>' % v)
            elif v in ('...', '…', ''): cells.append('<td class="sm">…</td>')
            else: cells.append('<td class="dv">%s</td>' % v)
        h.append('<tr>%s</tr>' % ''.join(cells))
    h.append('</tbody></table></div>')
    return ''.join(h)
unit('الجدول الجامع', 'مذاهب القراء العشرة في المواضع كلها بنظرة واحدة', [
    C(H('كيف تقرأ الجدول؟'), para(184)),
    C(H('الجدول'), '<p class="tx mute sm">اضغط على اسم القارئ لتمييز صفّه.</p>', table_html(), '<div class="nbox">%s</div>' % P(186)[0]),
], [mq('اختر القراء الذين لم يخرجوا عن أصولهم:', [N(x) for x in ['أبو عمرو', 'شعبة', 'حمزة', 'خلف العاشر', 'حفص', 'ابن كثير', 'نافع', 'يعقوب']], [0, 1, 2, 3], P(186)[0], multi=True),
    mq('في الجدول: «س ← خ» معناه:', ['استفهام في الأول وإخبار في الثاني', 'إخبار في الأول واستفهام في الثاني', 'استفهام في الموضعين'], 0, P(184)[0]),
    mq('و«ن» في الجدول رمز لـ:', ['زيادة النون', 'النازعات', 'نافع'], 0, P(184)[0])] + table_auto(), n=8)

# ── الجزء 14: الملحق والمصادر ──
unit('ملحق المتون والمصادر', 'باب الهمزتين من كلمة كاملًا من المنظومات الثلاث', [
    C(H('من الشاطبية (183–201): باب الهمزتين من كلمة'), '<p class="tx sm">%s</p>' % P(190)[0], verse_rows(B[192]['t'])),
    C(H('من الدرة (23–26): باب الهمزتين من كلمة'), '<p class="tx sm">%s</p>' % P(193)[0], verse_rows(B[195]['t'])),
    C(H('من الطيبة (175–191): باب الهمزتين من كلمة'), '<p class="tx sm">%s</p>' % P(196)[0], verse_rows(B[198]['t'])),
    C(H('المصادر'), *[para(i, 'tx li sm') for i in range(200, 205)], '<div class="nbox sm">%s</div>' % P(205)[0]),
    C('<div class="endsig"><b>%s</b><a href="../index.html" aria-label="خادم القرآن الكريم"><img src="seal-blue.webp" alt="" width="150" height="150"></a></div>' % P(187)[0], cls='end'),
], verse_auto(V_ANX), n=6)

# ───────────── الاختبار الشامل ─────────────
EXAM = dict(
    places=[random.sample([q for q in place_auto(PLACES[0], [c]) if 'كيف قرأ' in q['q']], 8) for c in CIT6] + [[q for q in EXTRA[p['k']] + place_auto(p) if ('كيف قرأ' in q['q'] or 'من خرج' in q['q'] or 'زاد نونًا' in q['q'])] for p in PLACES[1:]],
    core=[q for u in U[2:7] for q in u['quiz'] if q['p']],
    table=table_auto(),
    verse=verse_auto(V_BAB),
)

# ───────────── «قارئ وموضع» ─────────────
RAWI = ['قالون', 'ورش', 'ابن كثير', 'أبو عمرو', 'هشام', 'ابن ذكوان', 'شعبة', 'حفص', 'حمزة', 'الكسائي', 'أبو جعفر', 'رويس', 'روح', 'خلف العاشر']
ALIAS = {'شعبة': ['عاصم'], 'حفص': ['عاصم']}
EXP = []
for p in PLACES:
    row = {}
    for r in RAWI:
        for d in p['tfd']:
            if r in d['names'] or any(a in d['names'] for a in ALIAS.get(r, [])):
                row[r] = dict(f=d['form'], t=d['tail'], l='قرأ ' + d['line'])
                break
    EXP.append(dict(n=p['n'], c=p.get('cit', 'الرعد، الإسراء (موضعان)، المؤمنون، السجدة، الصافات (الثاني)'), r=row))
for p, e in zip(PLACES, EXP): assert len(e['r']) == len(RAWI), (p['n'], set(RAWI) - set(e['r']))

# بطاقات الحفظ
CARDS = []
for v in V_BAB + V_ANX:
    if v['full'] or '..' not in v['h2']:
        CARDS.append(dict(g='أبيات', f='<div class="cvn">%s (%s)</div><div class="vt">%s</div>' % (PN[v['p']], v['n'].strip('()'), v['h1']), b='<div class="vt">%s</div>' % v['h2']))
for p in PLACES[1:]:
    a, _ = FIVE_FN[p['k']]
    CARDS.append(dict(g='المواضع', f='من خالف أصله في %s؟' % p['n'], b=fn_html(a)))
for p in PLACES:
    for d in p['ijd']:
        CARDS.append(dict(g='المواضع', f='%s<br><b>%s</b>' % ({'six': 'المواضع الستة'}.get(p['k'], p['n']), d['rule']), b='، '.join('<span class="r b">%s</span>' % w for w in d['who'])))
for r in RUMUZ:
    CARDS.append(dict(g='الرموز', f='<div class="big q">%s</div>' % r['ex'], b='<b>%s</b><br>%s' % (r['nt'], r['mk'])))
# أبيات الطيبة 185 و191 ناقصة في موضعها، فبطاقاتها من الملحق
seen = set(); CC = []
for c in CARDS:
    if c['f'] in seen: continue
    seen.add(c['f']); CC.append(c)
CARDS = CC

# اسم المنظومة ورقم البيت بلون المنظومة الثابت في كل مكان (الكتاب: الشاطبية 7B1E2B، الدرة 1B6B3A، الطيبة 8A5D12)
PCLS = {'الشاطبية': 'pS', 'الدرة': 'pD', 'الطيبة': 'pT'}
PC_RE = re.compile(r'(?<![\u0621-\u064A])(الشاطبية|الدرة|الطيبة) \(([0-9][0-9–\-، ]*)\)')
def PC(s): return PC_RE.sub(lambda m: '<span class="%s b">%s (%s)</span>' % (PCLS[m.group(1)], m.group(1), m.group(2)), s)
def deep(o):
    if isinstance(o, str): return PC(o)
    if isinstance(o, list): return [deep(i) for i in o]
    if isinstance(o, dict): return {k: deep(v) for k, v in o.items()}
    return o
# رقم ثابت لكل سؤال (من نصه وإجابته) ورقم جزئه، لقسم «أخطائي»
import hashlib
def qid(q): return hashlib.md5((re.sub(r'<[^>]+>', '', q['q']) + '|' + re.sub(r'<[^>]+>', '', ' / '.join(q['o'][i] for i in q['a']))).encode()).hexdigest()[:10]
for i, u in enumerate(U):
    for q in u['quiz']: q['id'] = qid(q); q['u'] = i
UID = {q['id']: q['u'] for u in U for q in u['quiz']}
POOLU = [7] * 6 + [8, 9, 10, 11, 12]
for k, pool in enumerate(EXAM['places']):
    for q in pool: q['id'] = qid(q); q['u'] = UID.get(q['id'], POOLU[k])
for name, du in (('core', 6), ('table', 13), ('verse', 3)):
    for q in EXAM[name]: q['id'] = qid(q); q['u'] = UID.get(q['id'], du)
DATA = dict(U=[dict(t=u['t'], s=u['s'], h=''.join(u['items']), q=u['quiz'], n=u['n']) for u in U], EXAM=EXAM, EXP=EXP, RAWI=RAWI, CARDS=CARDS)
js_data = json.dumps(deep(DATA), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

TPL = open(D + '/page.html', encoding='utf-8').read()
out = TPL.replace('/*DATA*/', 'const DATA=' + js_data + ';')
os.makedirs(S + '/books', exist_ok=True)
open(S + '/books/istifham.html', 'w', encoding='utf-8').write(out)
bad = re.findall(r'&#\d+;|&quot;|&apos;|&amp;#', out)
assert not bad, bad[:5]
print('istifham ok', len(out), 'units', len(U), 'exam pools', {k: len(v) for k, v in EXAM.items()}, 'cards', len(CARDS))
