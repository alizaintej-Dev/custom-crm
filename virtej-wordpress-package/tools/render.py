"""Turns parsed document pages into WordPress page content (one wp:html block per page),
following the same conventions as the Virtechion package: breadcrumbs, last-updated line, on-page
navigation, FAQ with schema, placeholders marked in the text, one H1, JSON-LD."""
import re, json, html
from docparse import load

SITE = 'https://virtejtechnologies.com'
UPDATED = 'December 27, 2026'
IMG = '/wp-content/themes/virtej/assets/img/photos/'
TODO_WORDS = ('CONFIRM', 'ADD', 'PUBLIC', 'DECIDE', 'STACKS', 'FOUNDING', 'LEGAL', 'REVIEWS', 'WHITE-LABEL', 'OWNER', 'CASE STUDY', 'DO NOT')

LANGS = {
 'en': {'home': 'Home', 'updated': 'Last updated', 'faq_nav': 'FAQs', 'marquee': "Let's talk", 'book': 'Book a call', 'toc': 'On this page', 'crumb': 'Breadcrumb'},
 'de': {'home': 'Startseite', 'updated': 'Zuletzt aktualisiert', 'faq_nav': 'Häufige Fragen', 'marquee': 'Sprechen wir', 'book': 'Gespräch buchen', 'toc': 'Auf dieser Seite', 'crumb': 'Brotkrumen-Navigation', 'locs': 'Standorte', 'date': '27. Dezember 2026'},
 'nl': {'home': 'Home', 'updated': 'Laatst bijgewerkt', 'faq_nav': 'Veelgestelde vragen', 'marquee': 'Laten we praten', 'book': 'Gesprek plannen', 'toc': 'Op deze pagina', 'crumb': 'Kruimelpad', 'locs': 'Locaties', 'date': '27 december 2026'},
 'es': {'home': 'Inicio', 'updated': 'Última actualización', 'faq_nav': 'Preguntas frecuentes', 'marquee': 'Hablemos', 'book': 'Reservar una llamada', 'toc': 'En esta página', 'crumb': 'Ruta de navegación', 'locs': 'Ubicaciones', 'date': '27 de diciembre de 2026'},
}
LOCAL_NAME = {'de': 'Deutschland', 'nl': 'Nederland', 'es': 'España'}
FAQ_RE = r'(questions|faq|frequently|häufige fragen|veelgestelde vragen|preguntas frecuentes)'

def esc(s): return html.escape(s, quote=True)
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

class Site:
    """Page registry so links in the text resolve to real URLs."""
    def __init__(self, pages):
        self.pages = pages
        self.names = {}
        for p in pages:
            m = p['meta']
            if not m: continue
            nm = re.sub(r'\s*\((hub|BPO)\)', '', p['name'], flags=re.I).strip()
            self.names[nm.lower()] = m['url']
        extra = {'book a call': '/contact/', 'contact page': '/contact/', 'contact': '/contact/', 'case studies': '/case-studies/',
                 'tech placement': '/tech-placement/', 'privacy and compliance': '/workplace-monitoring/privacy-and-compliance/',
                 'privacy policy': '/privacy-policy/', 'terms': '/terms/', 'services': '/services/', 'about': '/about/', 'faq': '/faq/',
                 'locations': '/locations/', 'resources': '/resources/', 'white-label development': '/white-label-development/',
                 'it staff augmentation': '/staff-augmentation/', 'staff augmentation': '/staff-augmentation/'}
        for k, v in extra.items(): self.names.setdefault(k, v)
        self.by_url = {p['meta']['url']: p for p in pages if p['meta']}
    def link(self, label):
        return self.names.get(label.strip().lower())

PH = []  # (page url, text) placeholders found while rendering

def norm_todo(s):
    s = s.strip().rstrip('.')
    if s.upper() == s: s = s.lower()
    m = re.match(r'^([A-Z0-9][A-Z0-9 \-&,]*?)(?=[:.]|$)', s)
    if m and m.group(1).strip():
        head = m.group(1)
        s = head.lower() + s[len(head):]
    return s[0].upper() + s[1:] if s else s

def is_todo(s):
    letters = [c for c in s if c.isalpha()]
    if not letters: return False
    up = sum(c.isupper() for c in letters) / len(letters)
    return up > .6 or s.split(' ')[0].strip('.,:').upper() in TODO_WORDS

ARROW = re.compile(r'(?:\[([^\]]{2,80})\]|((?:See|Read|Learn|Visit|Talk|Book|Tell)[^→.\[\]]{2,80}?))\s*→\s*(/[^\s<]*)')

def inline(text, site, page_url=''):
    arrows = []
    def _arrow(m):
        arrows.append(((m.group(1) or m.group(2)).strip(), m.group(3))); return '\x00A%d\x00' % (len(arrows) - 1)
    text = ARROW.sub(_arrow, text)
    res = _inline(text, site, page_url)
    for i, (lab, u) in enumerate(arrows):
        res = res.replace('\x00A%d\x00' % i, '<a href="%s">%s</a>' % (u, esc(lab)))
    return res

def _inline(text, site, page_url=''):
    out, pos = [], 0
    for m in re.finditer(r'\[([^\]]+)\]', text):
        out.append(esc(text[pos:m.start()]))
        inner = m.group(1)
        if is_todo(inner):
            clean = norm_todo(inner)
            PH.append((page_url, clean))
            out.append('<span class="todo">' + esc(clean) + '</span>')
        else:
            url = site.link(inner)
            out.append('<a href="%s">%s</a>' % (url, esc(inner)) if url else esc(inner))
        pos = m.end()
    out.append(esc(text[pos:]))
    return ''.join(out)

def plain(text):
    t = re.sub(r'\[([A-Z0-9][^\]]*)\]', '', text) if False else text
    t = re.sub(r'\[([^\]]+)\]', lambda m: '' if is_todo(m.group(1)) else m.group(1), t)
    return re.sub(r'\s+', ' ', t).strip()

def crumbs(url, name, site, parent=None, lang='en'):
    items = [(LANGS[lang]['home'], '/')]
    if parent: items.append(parent)
    items.append((name, None))
    li = ''.join('<li><a href="%s">%s</a></li>' % (u, esc(n)) if u else '<li aria-current="page">%s</li>' % esc(n) for n, u in items)
    ld = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, **({'item': SITE + u} if u else {})} for i, (n, u) in enumerate(items)]}
    return '<nav class="crumbs" aria-label="%s"><ol>%s</ol></nav>' % (LANGS[lang]['crumb'], li), ld

def jsonld(*nodes):
    g = {'@context': 'https://schema.org', '@graph': [n for n in nodes if n]}
    return '<script type="application/ld+json">%s</script>' % json.dumps(g, ensure_ascii=False, separators=(',', ':'))

def split_qa(text):
    """'Q? A. Q2? A2.' -> [(q, a)]. Questions are single sentences ending in a question mark."""
    sents = re.split(r'(?<=[.?!])\s+(?=[A-Z\[“"])', text.strip())
    qa, cur = [], None
    for s in sents:
        if s.endswith('?'):
            cur = [s, []]; qa.append(cur)
        elif cur: cur[1].append(s)
    return [(q, ' '.join(a).strip()) for q, a in qa if a]

def table_from(cells):
    for k in range(6, 1, -1):
        if (len(cells) - k) % (k + 1) == 0 and len(cells) > k + 1:
            head = cells[:k]; rest = cells[k:]
            rows = [rest[i:i + k + 1] for i in range(0, len(rest), k + 1)]
            return head, rows
    return None

def faq_html(qas, site, url, heading='Questions'):
    items = []
    for i, (q, a) in enumerate(qas):
        items.append('<li%s><button type="button" aria-expanded="%s"><span>%s</span><i aria-hidden="true"></i></button><div class="acc-b"><div><p>%s</p></div></div></li>'
                     % (' class="open"' if i == 0 else '', 'true' if i == 0 else 'false', esc(q), inline(a, site, url)))
    ld = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in qas]}
    return '<section class="sec faq" id="faq" aria-labelledby="faq-h"><div class="wrap faq-grid"><h2 id="faq-h" class="big">%s</h2><ul class="acc" data-acc>%s</ul></div></section>' % (esc(heading), ''.join(items)), ld

def btn_target(label, anchors, first):
    if first: return '/contact/'
    l = label.lower()
    for text, sid in anchors:
        words = [w for w in re.findall(r'[a-z]+', l) if len(w) > 3 and w not in ('see', 'read', 'tell', 'need')]
        if words and any(w in text.lower() for w in words): return '#' + sid
    return '/contact/'

def render_doc(pg, site, parent=None, lang='en', post=False, cta_default='Tell us what you need. We reply with a plan and a price you can review before you commit.'):
    m, url, name = pg['meta'], pg['meta']['url'], pg['name']
    rest = pg['rest']
    ids = []
    # intro = paragraphs before first Heading3
    intro, buttons, closing, sections = [], None, None, []
    cur = None
    for st, t in rest:
        if st == 'Heading3':
            cur = {'h': t, 'b': []}; sections.append(cur); continue
        if t.startswith('Buttons:'):
            buttons = re.findall(r'\[([^\]]+)\]', t); continue
        if t.startswith('Closing CTA:'):
            closing = t[len('Closing CTA:'):].strip(); continue
        (cur['b'] if cur else intro).append((st, t))
    L = LANGS[lang]
    cr, bc = crumbs(url, (pg['h1'] if post else (LOCAL_NAME.get(lang) or name_short(name))), site, parent, lang)
    for s in sections: s['hc'] = re.sub(r'\s*\[[^\]]+\]', '', s['h']).strip()
    anchors = [(s['hc'], slug(s['hc'])) for s in sections]
    lede = [t for st, t in intro]
    hero_btns = ''
    if buttons:
        bs = []
        for i, b in enumerate(buttons):
            bs.append('<a class="%s" href="%s">%s</a>' % ('btn-dark' if i == 0 else 'btn-out', btn_target(b, anchors, i == 0), esc(b)))
        hero_btns = '<div class="actions">%s</div>' % ''.join(bs)
    if post:
        mm = pg['meta']
        byline = '<p class="byline">By %s &middot; Published %s &middot; Updated %s</p>' % (
            esc((mm.get('author') or 'Virtej Technologies').split(',')[0]), inline(mm.get('pub') or '[DATE]', site, url).replace('class="todo">date', 'class="todo">publish date'), UPDATED)
        lede_html = ''
        for i, t in enumerate(lede):
            mm2 = re.match(r'^(Short answer\.)\s*(.*)$', t)
            if i == 0 and mm2: lede_html += '<div class="answer-box"><b>%s</b> %s</div>' % (esc(mm2.group(1)), inline(mm2.group(2), site, url))
            else: lede_html += '<p class="lead">%s</p>' % inline(t, site, url)
        hero = ('<section class="hero page-hero doc-hero post-hero" aria-labelledby="ph-h"><div class="wrap hero-inner">%s<h1 id="ph-h">%s</h1>%s%s</div></section>') % (cr, esc(pg['h1']), byline, lede_html)
    else:
        hero = ('<section class="hero page-hero doc-hero" aria-labelledby="ph-h"><div class="wrap hero-inner">%s<h1 id="ph-h">%s</h1>'
            '<p class="updated">%s: %s</p>%s%s</div></section>') % (
        cr, esc(pg['h1']), L['updated'], L.get('date', UPDATED),
        ''.join('<p class="lead">%s</p>' % inline(t, site, url) if i == 0 else '<p class="lead-2">%s</p>' % inline(t, site, url) for i, t in enumerate(lede)),
        hero_btns)
    nav_items = [(s['hc'], slug(s['hc'])) for s in sections if s['b']]
    nav = ''
    if len(nav_items) > 1:
        nav = '<nav class="doc-nav" aria-label="' + L['toc'] + '"><div class="wrap"><ol>%s</ol></div></nav>' % ''.join(
            '<li><a href="#%s">%s</a></li>' % (sid, esc(h if not re.match(FAQ_RE, h, re.I) else L['faq_nav'])) for h, sid in nav_items)
    body, lds, faq_done = [], [bc], False
    n = 0
    for s in sections:
        h, blocks = s['h'], s['b']
        h_vis = h
        h = re.sub(r'\s*\[[^\]]+\]', '', h).strip()
        sid = slug(h)
        if re.match(FAQ_RE, h, re.I):
            qas = []
            for st, t in blocks:
                if t.startswith('Closing CTA:'): closing = t[12:].strip(); continue
                qas += split_qa(t)
            if qas:
                fh, fld = faq_html(qas, site, url, h); body.append(fh); lds.append(fld); faq_done = True
            continue
        n += 1
        inner, i = [], 0
        while i < len(blocks):
            st, t = blocks[i]
            if st == 'Table':
                rows = [x.split('\x1f') for x in t.split('\x1e')]
                head, body_rows = rows[0], rows[1:]
                inner.append('<div class="tbl-wrap" tabindex="0"><table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                    ''.join('<th scope="col">%s</th>' % inline(c, site, url) if c else '<td></td>' for c in head),
                    ''.join('<tr><th scope="row">%s</th>%s</tr>' % (inline(r[0], site, url), ''.join('<td>%s</td>' % inline(c, site, url) for c in r[1:])) for r in body_rows)))
                i += 1
                continue
            if st == 'Compact':
                run = []
                while i < len(blocks) and blocks[i][0] == 'Compact':
                    run.append(blocks[i][1]); i += 1
                tb = table_from(run) if re.search(r'compar|versus|\bvs\b|difference', h, re.I) and len(run) > 8 else None
                if tb:
                    head, rows = tb
                    inner.append('<div class="tbl-wrap" tabindex="0"><table class="tbl"><thead><tr><td></td>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                        ''.join('<th scope="col">%s</th>' % inline(c, site, url) for c in head),
                        ''.join('<tr><th scope="row">%s</th>%s</tr>' % (inline(r[0], site, url), ''.join('<td>%s</td>' % inline(c, site, url) for c in r[1:])) for r in rows)))
                else:
                    ordered = re.search(r'how .*works|steps|process|what happens|how we', h, re.I) is not None
                    tag = 'ol' if ordered else 'ul'
                    lis = []
                    for it in run:
                        mm = re.match(r'^([^.:]{3,60}[.:])\s+(.+)$', it) if ordered else None
                        lis.append('<li>%s</li>' % (('<b>%s</b> %s' % (inline(mm.group(1), site, url), inline(mm.group(2), site, url))) if mm else inline(it, site, url)))
                    inner.append('<%s class="%s">%s</%s>' % (tag, 'steps doc-steps' if ordered else 'checks', ''.join(lis), tag))
                continue
            i += 1
            lk = re.match(r'^\[([^\]]+)\]\s*→\s*(\S+)$', t)
            if lk:
                inner.append('<p><a class="btn-dark" href="%s">%s</a></p>' % (lk.group(2), esc(lk.group(1)))); continue
            inner.append('<p>%s</p>' % inline(t, site, url))
        wide = any('tbl-wrap' in x for x in inner)
        callout = re.search(r'not a fit|who signs|privacy|disclaimer|limits|key takeaways', h, re.I) is not None
        cls = 'sec doc-sec%s%s' % (' alt' if n % 2 == 0 else '', ' callout-sec' if callout else '')
        body.append('<section class="%s" id="%s" aria-labelledby="%s-h"><div class="wrap doc-grid%s"><div class="doc-head"><h2 id="%s-h" class="big">%s</h2></div><div class="doc-body">%s</div></div></section>' % (
            cls, sid, sid, ' wide' if wide else '', sid, inline(h_vis, site, url), ''.join(inner)))
    cta_text = closing or cta_default
    cta_btn = re.findall(r'\[([^\]]+)\]', cta_text)
    cta_msg = re.sub(r'\s*\[[^\]]+\]\s*$', '', cta_text).strip()
    closing_html = ('<section class="closing" aria-labelledby="c-h"><div class="marquee" aria-hidden="true"><div>%s</div></div><div class="wrap closing-in"><div><h2 id="c-h">%s</h2></div><a class="big-btn" href="/contact/">%s</a></div></section>') % (
        ''.join("<span>%s</span>" % esc(L['marquee']) for _ in range(4)), inline(cta_msg, site, url), esc(cta_btn[-1] if cta_btn and not is_todo(cta_btn[-1]) else L['book']))
    page_ld = None
    author = ''
    if post:
        author = ('<section class="sec doc-sec alt" aria-labelledby="au-h"><div class="wrap"><h2 id="au-h" class="sr">About the author</h2><article class="leader"><span class="avatar" aria-hidden="true">AT</span><div><h3>Alizain Tejani</h3><p class="tag-line">Founder and CEO, Virtej Technologies</p><p>Alizain has a background in talent acquisition, IT consulting, HR, and training and development. He leads Virtej\'s client relationships and delivery.</p></div></article></div></section>')
    return hero + nav + ''.join(body) + author + closing_html, lds

def name_short(n): return re.sub(r'\s*\((hub|BPO)\)', '', n, flags=re.I).replace(' (German)', '').replace(' (Dutch)', '').replace(' (Spanish)', '').strip()

def wrap_main(inner, lds, cls='doc'):
    return '<!-- wp:html -->\n<main id="main" class="%s">\n%s\n%s\n</main>\n<!-- /wp:html -->\n' % (cls, inner, jsonld(*lds))

CS_FIELDS = re.compile(r'Industry:\s*(?P<industry>.*?)\s*·\s*(?:Location:\s*(?P<loc>.*?)\s*·\s*)?Service:\s*(?P<svc>.*?)\s+(?:The (?:need|problem)\.)\s*(?P<need>.*?)\s+What we did\.\s*(?P<did>.*?)\s+Result\.\s*(?P<res>.*)$', re.S)

def render_case(pg, site):
    m, url = pg['meta'], pg['meta']['url']
    raw = pg['cs_raw']
    raw = re.sub(r'^.*?(?=Industry:)', '', raw, flags=re.S)
    f = CS_FIELDS.search(raw.replace('\n', ' '))
    h1 = pg['h1'] or pg['name']
    # H1 is the first sentence-less chunk before "Industry:" in cs_raw
    mh = re.match(r'^(.*?)\s+Industry:', pg['cs_raw'].replace('\n', ' '))
    if mh: h1 = mh.group(1).strip()
    d = f.groupdict()
    tail = d['res']
    cta_m = re.search(r'\s*(\[[^\]]+\])\s*→\s*(\S+)\s*$', tail)
    cta = None
    if cta_m: cta = (cta_m.group(1).strip('[]'), cta_m.group(2)); tail = tail[:cta_m.start()]
    cr, bc = crumbs(url, h1, site, ('Case studies', '/case-studies/'))
    facts = [('Industry', d['industry'])] + ([('Location', d['loc'])] if d['loc'] else []) + [('Service', d['svc'])]
    fh = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, inline(v, site, url)) for k, v in facts)
    hero = '<section class="hero page-hero doc-hero" aria-labelledby="ph-h"><div class="wrap hero-inner">%s<h1 id="ph-h">%s</h1><p class="updated">Last updated: %s</p><dl class="facts-bar">%s</dl></div></section>' % (cr, esc(h1), UPDATED, fh)
    def sec(title, text, n):
        return '<section class="sec doc-sec%s" id="%s" aria-labelledby="%s-h"><div class="wrap doc-grid"><div class="doc-head"><h2 id="%s-h" class="big">%s</h2></div><div class="doc-body"><p>%s</p></div></div></section>' % (' alt' if n % 2 == 0 else '', slug(title), slug(title), slug(title), title, inline(text, site, url))
    body = sec('The need' if 'need' in raw[:400].lower() else 'The problem', d['need'], 1) + sec('What we did', d['did'], 2) + sec('Result', tail.strip(), 3)
    btn = ('<a class="big-btn" href="%s">%s</a>' % (cta[1], esc(cta[0]))) if cta else '<a class="big-btn" href="/contact/">Talk to us</a>'
    closing = '<section class="closing" aria-labelledby="c-h"><div class="marquee" aria-hidden="true"><div>%s</div></div><div class="wrap closing-in"><div><h2 id="c-h">Want a result like this?</h2><p>Tell us what you need. We reply with a plan and a price you can review before you commit.</p></div>%s</div></section>' % (''.join("<span>Let's talk</span>" for _ in range(4)), btn)
    page = {'@type': 'WebPage', 'name': h1, 'url': SITE + url, 'isPartOf': {'@id': SITE + '/#website'}, 'publisher': {'@id': SITE + '/#organization'}}
    return wrap_main(hero + body + closing, [bc, page], 'doc'), h1

def render_faq_page(pg, site):
    m, url = pg['meta'], pg['meta']['url']
    qas = []
    intro = []
    for st, t in pg['rest']:
        if st == 'Heading3': continue
        if t.startswith('Closing CTA:'): continue
        q = split_qa(t)
        if q: qas += q
        else: intro.append(t)
    cr, bc = crumbs(url, 'FAQ', site)
    hero = '<section class="hero page-hero doc-hero" aria-labelledby="ph-h"><div class="wrap hero-inner">%s<h1 id="ph-h">%s</h1><p class="updated">Last updated: %s</p>%s</div></section>' % (cr, esc(pg['h1']), UPDATED, ''.join('<p class="lead">%s</p>' % inline(t, site, url) for t in intro[:1]))
    fh, fld = faq_html(qas, site, url)
    fh = fh.replace('<h2 id="faq-h" class="big">Questions</h2>', '<h2 id="faq-h" class="big">Answers to the questions buyers ask first</h2>')
    closing = '<section class="closing" aria-labelledby="c-h"><div class="marquee" aria-hidden="true"><div>%s</div></div><div class="wrap closing-in"><div><h2 id="c-h">Still have a question?</h2><p>Tell us the role or the project. We reply with engineer profiles or a fixed-price scope for you to review.</p></div><a class="big-btn" href="/contact/">Book a call</a></div></section>' % ''.join("<span>Ask us</span>" for _ in range(4))
    return wrap_main(hero + fh + closing, [bc, fld], 'doc'), len(qas)
