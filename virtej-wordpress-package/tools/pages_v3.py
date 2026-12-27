"""Layouts for market (location) pages, articles and case studies. Each reads the owner's content; nothing is invented.
Reuses the component styles of the service pages and adds lc-, ar- and cs2- components."""
import re, math
from render import *
from service_v2 import ic, SPOT, sections_of, find, items
from service_generic import pick_icon, band, PH

THEMES = ['th-blue', 'th-sky', 'th-lime', 'th-ink', 'th-coral', 'th-mint']
LABELS = {
 'en': dict(contract='You contract with', from_='Delivered from', services='Services here', market='Market', go='See the service'),
 'de': dict(contract='Vertrag mit', from_='Geliefert aus', services='Leistungen', market='Markt', go='Mehr erfahren'),
 'nl': dict(contract='Contract met', from_='Geleverd vanuit', services='Diensten', market='Markt', go='Bekijk de dienst'),
 'es': dict(contract='Contrato con', from_='Entrega desde', services='Servicios', market='Mercado', go='Ver el servicio'),
}
CLOSE = {'en': 'Tell us what you need. We reply with a plan and a price you can review before you commit.', 'de': 'Sprechen wir über Ihr Projekt.', 'nl': 'Laten we over uw project praten.', 'es': 'Hablemos de su proyecto.'}
COUNTRY = {'/locations/usa/': 'United States', '/locations/canada/': 'Canada', '/locations/united-kingdom/': 'United Kingdom', '/locations/malaysia/': 'Malaysia', '/locations/singapore/': 'Singapore',
           '/locations/uae/': 'UAE', '/locations/pakistan/': 'Pakistan', '/locations/australia/': 'Australia', '/locations/new-zealand/': 'New Zealand',
           '/de/softwareentwicklung-agentur/': 'Deutschland', '/nl/it-detachering/': 'Nederland', '/es/desarrollo-de-software-a-medida/': 'España'}
ORDER = list(COUNTRY)
LM = {'/locations/usa/': ('lm-usa', 'The Statue of Liberty'), '/locations/canada/': ('lm-canada', 'The CN Tower in Toronto'), '/locations/united-kingdom/': ('lm-uk', 'Big Ben in London'),
      '/locations/malaysia/': ('lm-malaysia', 'The Petronas Towers in Kuala Lumpur'), '/locations/singapore/': ('lm-singapore', 'Marina Bay Sands in Singapore'), '/locations/uae/': ('lm-uae', 'The Burj Khalifa in Dubai'),
      '/locations/pakistan/': ('lm-pakistan', 'The Mazar-e-Quaid in Karachi'), '/locations/australia/': ('lm-australia', 'The Sydney Opera House'), '/locations/new-zealand/': ('lm-nz', 'The Sky Tower in Auckland'),
      '/de/softwareentwicklung-agentur/': ('lm-de', 'Das Brandenburger Tor in Berlin'), '/nl/it-detachering/': ('lm-nl', 'Grachtenhuizen in Amsterdam'), '/es/desarrollo-de-software-a-medida/': ('lm-es', 'La Sagrada Familia en Barcelona')}
def lm_img(url, eager=False):
    f, alt = LM[url]
    return '<figure class="ph lc-ph"><img src="%s" alt="%s" width="800" height="600" loading="%s"></figure>' % (PH(f), esc(alt), 'eager' if eager else 'lazy')

def lang_of(url): return {'/de/': 'de', '/nl/': 'nl', '/es/': 'es'}.get(url[:4], 'en')
def closing(msg, L, lang):
    return '<section class="closing" aria-labelledby="c-h"><div class="marquee" aria-hidden="true"><div>%s</div></div><div class="wrap closing-in"><div><h2 id="c-h">%s</h2></div><a class="big-btn" href="/contact/">%s</a></div></section>' % (''.join('<span>%s</span>' % esc(LANGS[lang]['marquee']) for _ in range(4)), esc(msg), esc(LANGS[lang]['book']))

# ===================== market pages
def render_location(pg, site):
    url = pg['meta']['url']; lang = lang_of(url); L = LANGS[lang]; T = LABELS[lang]; I = lambda t: inline(t, site, url)
    intro, secs, order = sections_of(pg)
    theme = THEMES[ORDER.index(url) % len(THEMES)]
    country = COUNTRY[url]
    cr, bc = crumbs(url, country, site, (L.get('locs', 'Locations'), '/locations/'), lang)
    alltext = ' '.join(t for st, t in pg['rest'])
    entity = 'Virtechion Inc.' if 'Virtechion Inc' in alltext else ('Virtej Technologies' if re.search(r'Virtej Technologies', ' '.join(t for k, v in secs.items() for st, t in v if re.search(r'contract|terms|vertr|contrato|contract', k, re.I)) or '') else None)
    offices = [o for o in ('Karachi', 'Kuala Lumpur') if o in ' '.join(t for st, t in intro) + ' ' + alltext]
    list_secs = [k for k in order if any(st == 'Compact' for st, t in secs[k]) and not re.match(FAQ_RE, k, re.I)]
    svc_key = list_secs[0] if list_secs else None
    n_svc = len(items(secs[svc_key])) if svc_key else 0
    rows = []
    if entity: rows.append(('doc', T['contract'], entity))
    if offices: rows.append(('pin', T['from_'], ' &amp; '.join(offices) if lang == 'en' else ' / '.join(offices)))
    if n_svc: rows.append(('layers', T['services'], str(n_svc)))
    passport = '<div class="hc lc-pass">' + lm_img(url, True) + '<span class="lc-kicker">%s</span><b class="lc-country"%s>%s</b><ul>%s</ul></div>' % (esc(T['market']), '' if lang == 'en' else ' lang="%s"' % lang, esc(country), ''.join('<li><span>%s</span><em>%s</em><b>%s</b></li>' % (ic(i), esc(a), b if i == 'pin' else esc(b)) for i, a, b in rows))
    lede = ''.join('<p class="lead">%s</p>' % I(t) for st, t in intro[:1])
    out = ['<section class="hero page-hero sv-hero lc-hero" aria-labelledby="ph-h"><div class="wrap sv-hero-grid"><div class="sv-hero-copy">%s<h1 id="ph-h">%s</h1><p class="updated">%s: %s</p>%s<div class="actions"><a class="btn-dark" href="/contact/">%s</a></div></div><div class="sv-hero-vis sv-hero-art"><span class="sv-blob" aria-hidden="true"></span>%s<span class="lc-watermark" aria-hidden="true">%s</span></div></div></section>' % (cr, esc(pg['h1']), L['updated'], L.get('date', UPDATED), lede, esc(L['book']), passport, esc(country))]
    nav_items = [(re.sub(r'\s*\[[^\]]+\]', '', k), slug(re.sub(r'\s*\[[^\]]+\]', '', k))) for k in order if secs[k]]
    out.append('<nav class="doc-nav" aria-label="%s"><div class="wrap"><ol>%s</ol></div></nav>' % (L['toc'], ''.join('<li><a href="#%s">%s</a></li>' % (s, esc(L['faq_nav'] if re.match(FAQ_RE, k, re.I) else k)) for k, s in nav_items)))
    lds = [bc]; info = []; steps_done = False
    def flush_info():
        if not info: return
        cards = ''.join('<article><span class="sv-ic">%s</span><h3>%s</h3>%s</article>' % (ic(i), h, body) for i, h, body in info)
        out.append('<section class="sec sv-sec lc-infosec" id="%s" aria-label="%s"><div class="wrap"><div class="lc-info n%d">%s</div></div></section>' % ('details', esc(L['toc']), len(info), cards)); info.clear()
    for k0 in order:
        blocks = secs[k0]; k = re.sub(r'\s*\[[^\]]+\]', '', k0).strip(); sid = slug(k)
        its = items(blocks); paras = [t for st, t in blocks if st not in ('Compact', 'Table')]
        if re.match(FAQ_RE, k, re.I):
            flush_info()
            qas = []
            for st, t in blocks: qas += split_qa(t)
            fh, fld = faq_html(qas, site, url, k0); lds.append(fld); out.append(fh); continue
        if its and k == svc_key:
            flush_info(); tiles = []
            for i, t in enumerate(its):
                m = re.match(r'^\[([^\]]+)\]\s*(.*)$', t); first_link = None
                if m and not is_todo(m.group(1)):
                    lab = m.group(1); u = site.link(lab); rest = m.group(2)
                    title = lab[0].upper() + lab[1:]
                    desc = re.sub(r'^(and|und|en|y)\s+', '', rest).strip(' :')
                    if re.match(r'^\[', rest):  # "[A] and [B]": link the second label too
                        mm = re.match(r'^and\s+\[([^\]]+)\]\s*(.*)$', rest); desc = ''
                        if mm: title += ' and ' + mm.group(1); desc = mm.group(2)
                    tag, attrs = ('a', ' href="%s"' % u) if u else ('div', '')
                    tiles.append('<%s class="lc-tile"%s><span class="sv-ic">%s</span><h3>%s</h3>%s%s</%s>' % (tag, attrs, ic(pick_icon(t, i)), esc(title), ('<p>%s</p>' % I(desc)) if desc else '', '<span class="lc-go" aria-hidden="true">&rarr;</span>' if u else '', tag))
                else:
                    mm = re.match(r'^([^.:]{3,70})[.:]\s+(.+)$', t)
                    title, desc = (mm.group(1), mm.group(2)) if mm else (t, '')
                    tiles.append('<div class="lc-tile"><span class="sv-ic">%s</span><h3>%s</h3>%s</div>' % (ic(pick_icon(t, i)), I(title), ('<p>%s</p>' % I(desc)) if desc else ''))
            out.append('<section class="sec sv-sec lc-svc" id="%s" aria-labelledby="%s-h"><div class="wrap"><h2 id="%s-h" class="big">%s</h2><div class="lc-tiles n%d">%s</div></div></section>' % (sid, sid, sid, esc(k), len(its), ''.join(tiles)))
        elif its:  # a second list: steps
            flush_info()
            sp = ''.join('<li><span class="sv-spot">%s</span><span class="sv-n">%d</span><h3>%s</h3></li>' % (SPOT[(i % 4) + 1], i + 1, I(t.rstrip('.'))) for i, t in enumerate(its))
            out.append('<section class="sec sv-sec sv-how" id="%s" aria-labelledby="%s-h"><div class="wrap"><h2 id="%s-h" class="big">%s</h2><ol class="sv-steps n%d">%s</ol></div></section>' % (sid, sid, sid, esc(k), len(its), sp))
        else:
            ico = 'clock' if re.search(r'hours|arbeitszeit|werktijd|horario', k, re.I) else ('pin' if re.search(r'office|büro|kantoor|oficina', k, re.I) else 'doc')
            body = ''.join('<p>%s</p>' % I(t) for t in paras)
            if ico == 'pin': body = body.replace('<p>', '<p><address>', 1).replace('</p>', '</address></p>', 1) if '<address>' not in body else body
            info.append((ico, inline(k0, site, url), body))
    flush_info()
    cta = [t for k in secs for st, t in secs[k] if t.startswith('Closing CTA:')]
    msg = re.sub(r'\s*\[[^\]]+\]\s*$', '', cta[0][12:].strip()) if cta else CLOSE[lang]
    out.append(closing(msg, L, lang))
    return wrap_main(''.join(out), lds, ('doc sv ' + theme + ' dk-ink') + ('' if lang == 'en' else '" lang="%s' % lang))

# ===================== articles
CAT = {'/resources/what-is-staff-augmentation/': ('Staff augmentation', '/staff-augmentation/', 'IT staff augmentation', 'p-loft', 'Developers at their desks in a bright office'),
       '/resources/how-to-run-a-workplace-monitoring-pilot/': ('Workplace monitoring', '/workplace-monitoring/', 'Workplace monitoring', 'p-control-room', 'An operator monitoring screens in a control room'),
       '/resources/how-to-choose-a-white-label-development-partner/': ('White-label', '/white-label-development/', 'White-label development', 'p-notes', 'Colleagues pointing at notes on a wall')}

def read_minutes(pg):
    words = sum(len(re.sub(r'\[[^\]]+\]', '', t).split()) for st, t in pg['rest'] if st != 'Table')
    return max(2, round(words / 210))

def render_post(pg, site):
    url = pg['meta']['url']; mm = pg['meta']; I = lambda t: inline(t, site, url)
    cat, svc_url, svc_name, photo, alt = CAT[url]
    intro, secs, order = sections_of(pg)
    cr, bc = crumbs(url, pg['h1'], site, ('Resources', '/resources/'))
    mins = read_minutes(pg)
    pub = inline(mm.get('pub') or '[DATE]', site, url).replace('class="todo">date', 'class="todo">publish date')
    ans = intro[0][1] if intro else ''
    m2 = re.match(r'^(Short answer\.)\s*(.*)$', ans)
    answer = '<div class="answer-box"><b>%s</b> %s</div>' % (esc(m2.group(1)), I(m2.group(2))) if m2 else '<p class="lead">%s</p>' % I(ans)
    hero = ('<section class="hero page-hero ar-hero" aria-labelledby="ph-h"><div class="wrap ar-hero-in">%s<div class="ar-meta"><span class="ar-cat">%s</span><span>%d min read</span></div><h1 id="ph-h">%s</h1>'
            '<div class="ar-by"><span class="avatar" aria-hidden="true">AT</span><p><b>%s</b><br><small>Published %s &middot; Updated %s</small></p></div>%s</div></section>') % (
            cr, esc(cat), mins, esc(pg['h1']), esc((mm.get('author') or 'Alizain Tejani, Founder and CEO, Virtej Technologies').split(',')[0]), pub, UPDATED, answer)
    figure = '<div class="wrap"><figure class="ph ar-photo"><img src="%s" alt="%s" width="1600" height="667" loading="eager"></figure></div>' % (PH(photo), esc(alt))
    toc_items = [(re.sub(r'\s*\[[^\]]+\]', '', k), slug(re.sub(r'\s*\[[^\]]+\]', '', k))) for k in order if secs[k] and k != '_meta']
    toc = '<aside class="ar-toc" aria-label="On this page"><p>On this page</p><ol>%s</ol></aside>' % ''.join('<li><a href="#%s">%s</a></li>' % (s, esc('FAQs' if re.match(r'questions$', k, re.I) else k)) for k, s in toc_items)
    body = []; lds = [bc]; i = 0; cta_link = None
    keys = [k for k in order if k != '_meta']
    while i < len(keys):
        k0 = keys[i]; blocks = secs[k0]; k = re.sub(r'\s*\[[^\]]+\]', '', k0).strip(); sid = slug(k)
        its = items(blocks); paras = [t for st, t in blocks if st not in ('Compact', 'Table')]
        tbl = [t for st, t in blocks if st == 'Table']
        if re.match(r'questions$', k, re.I):
            qas = []
            for st, t in blocks:
                lk = re.match(r'^\[([^\]]+)\]\s*→\s*(\S+)$', t)
                if lk: cta_link = (lk.group(1), lk.group(2)); continue
                if t.startswith('About the author'): continue
                qas += split_qa(t)
            fh, fld = faq_html(qas, site, url, 'Questions'); lds.append(fld)
            body.append(fh.replace('<section class="sec faq" id="faq" aria-labelledby="faq-h"><div class="wrap faq-grid">', '<section class="ar-faq" id="faq" aria-labelledby="faq-h"><div class="ar-faq-in">').replace('<h2 id="faq-h" class="big">', '<h2 id="faq-h" class="ar-h">')); i += 1; continue
        if re.match(r'key takeaways', k, re.I):
            body.append('<section class="ar-take" id="%s" aria-labelledby="%s-h"><h2 id="%s-h" class="ar-h">%s</h2><ul>%s</ul></section>' % (sid, sid, sid, esc(k), ''.join('<li>%s%s</li>' % (ic('check'), I(t)) for t in its))); i += 1; continue
        ms = re.match(r'^Step (\d+):\s*(.+)$', k)
        if ms:
            body.append('<section class="ar-step" id="%s" aria-labelledby="%s-h"><span class="ar-n">%s</span><div><h2 id="%s-h" class="ar-h">%s</h2>%s</div></section>' % (sid, sid, ms.group(1), sid, esc(ms.group(2)), ''.join('<p>%s</p>' % I(t) for t in paras))); i += 1; continue
        if re.match(r'the five checks', k, re.I):
            cs = []
            for t in paras:
                mm2 = re.match(r'^(\d+)\.\s+([^.]+\.)\s+(.*)$', t)
                cs.append('<li><span class="ar-n">%s</span><div><h3>%s</h3><p>%s</p></div></li>' % ((mm2.group(1), I(mm2.group(2).rstrip('.')), I(mm2.group(3))) if mm2 else ('', '', I(t))))
            body.append('<section class="ar-checks" id="%s" aria-labelledby="%s-h"><h2 id="%s-h" class="ar-h">%s</h2><ol>%s</ol></section>' % (sid, sid, sid, esc(k), ''.join(cs))); i += 1; continue
        if re.match(r'when to choose', k, re.I) and i + 1 < len(keys) and re.match(r'when to choose', keys[i + 1], re.I):
            k2 = keys[i + 1]; its2 = items(secs[k2])
            def col(h, lst, cls): return '<div class="ar-vs-col %s"><h3>%s</h3><ul>%s</ul></div>' % (cls, esc(h), ''.join('<li>%s%s</li>' % (ic('check'), I(t)) for t in lst))
            body.append('<section class="ar-vs" id="%s" aria-label="%s"><h2 class="ar-h">When each one fits</h2><div class="ar-vs-grid">%s%s</div></section>' % (sid, esc(k), col(k, its, 'a'), col(k2, its2, 'b'))); i += 2; continue
        if its and re.search(r'mistake|red flag', k, re.I):
            body.append('<section class="ar-warn" id="%s" aria-labelledby="%s-h"><h2 id="%s-h" class="ar-h">%s</h2><ul>%s</ul></section>' % (sid, sid, sid, esc(k), ''.join('<li>%s%s</li>' % (ic('x'), I(t)) for t in its))); i += 1; continue
        if its and re.search(r'questions to put', k, re.I):
            body.append('<section class="ar-ask" id="%s" aria-labelledby="%s-h"><h2 id="%s-h" class="ar-h">%s</h2><ol>%s</ol></section>' % (sid, sid, sid, esc(k), ''.join('<li>%s</li>' % I(t) for t in its))); i += 1; continue
        if its:
            body.append('<section class="ar-sec" id="%s" aria-labelledby="%s-h"><h2 id="%s-h" class="ar-h">%s</h2><ul class="checks">%s</ul></section>' % (sid, sid, sid, esc(k), ''.join('<li>%s</li>' % I(t) for t in its))); i += 1; continue
        if tbl:
            rows = [x.split('\x1f') for x in tbl[0].split('\x1e')]; hd = rows[0]
            th = ''.join('<th scope="col"%s>%s</th>' % (' class="us"' if j == 1 else '', I(c) if c else '') for j, c in enumerate(hd))
            bd = ''.join('<tr><th scope="row">%s</th>%s</tr>' % (I(r[0]), ''.join('<td%s>%s</td>' % (' class="us"' if j == 0 else '', I(c)) for j, c in enumerate(r[1:]))) for r in rows[1:])
            body.append('<section class="ar-sec" id="%s" aria-labelledby="%s-h"><h2 id="%s-h" class="ar-h">%s</h2><div class="tbl-wrap sv-tbl" tabindex="0"><table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></section>' % (sid, sid, sid, esc(k), th, bd)); i += 1; continue
        if re.match(r'how virtej works', k, re.I):
            body.append('<section class="ar-cta" id="%s" aria-labelledby="%s-h"><h2 id="%s-h" class="ar-h">%s</h2>%s</section>' % (sid, sid, sid, esc(k), ''.join('<p>%s</p>' % I(t) for t in paras))); i += 1; continue
        body.append('<section class="ar-sec" id="%s" aria-labelledby="%s-h"><h2 id="%s-h" class="ar-h">%s</h2>%s</section>' % (sid, sid, sid, esc(k), ''.join('<p>%s</p>' % I(t) for t in paras))); i += 1
    others = [(u, CAT[u]) for u in CAT if u != url]
    nxt = ''.join('<a class="cs-card" href="%s"><span class="tag-line">%s</span><h3>%s</h3><span class="read">Read the guide</span></a>' % (u, esc(c[0]), esc(site.by_url[u]['h1'])) for u, c in others)
    related = ('<section class="sec ar-after" aria-label="Keep reading"><div class="wrap"><div class="ar-svc"><span class="sv-ic">%s</span><div><h2>%s</h2><p>See how Virtej does this, with prices and terms in writing.</p></div><a class="btn-dark" href="%s">%s</a></div><h2 class="ar-more">More guides</h2><div class="cs-grid ar-grid">%s</div></div></section>'
               % (ic('layers'), esc(cta_link[0] if cta_link else svc_name), cta_link[1] if cta_link else svc_url, esc(svc_name), nxt))
    author = '<section class="sec doc-sec alt" aria-labelledby="au-h"><div class="wrap"><h2 id="au-h" class="sr">About the author</h2><article class="leader"><span class="avatar" aria-hidden="true">AT</span><div><h3>Alizain Tejani</h3><p class="tag-line">Founder and CEO, Virtej Technologies</p><p>Alizain has a background in talent acquisition, IT consulting, HR, and training and development. He leads Virtej\'s client relationships and delivery.</p></div></article></div></section>'
    main = '<div class="wrap ar-grid2">%s<article class="ar-body">%s</article></div>' % (toc, ''.join(body))
    return wrap_main(hero + figure + '<section class="sec ar-sec-wrap">%s</section>' % main + author + related + closing('Tell us what you need. We reply with a plan and a price you can review before you commit.', LANGS['en'], 'en'), lds, 'doc ar')

# ===================== case studies
CS_PHOTO = {'/case-studies/fintech-engineering-team/': ('p-loft', 'Developers at their desks in a bright office'), '/case-studies/oracle-developers-relocation/': ('p-meeting-row', 'People seated in a row at a conference table'),
            '/case-studies/inventory-portal/': ('p-warehouse', 'A warehouse worker holding a tablet between stock shelves'), '/case-studies/agent-banking-mobile/': ('p-pros', 'Professionals discussing in an office'),
            '/case-studies/food-and-beverage-software/': ('p-screens', 'An operator watching a wall of screens'), '/case-studies/white-label-shopify-build/': ('p-three-laptop', 'Three colleagues reviewing work together on a laptop')}
CS_THEME = {'/case-studies/fintech-engineering-team/': 'th-blue', '/case-studies/oracle-developers-relocation/': 'th-ink', '/case-studies/inventory-portal/': 'th-mint', '/case-studies/agent-banking-mobile/': 'th-sky', '/case-studies/food-and-beverage-software/': 'th-coral', '/case-studies/white-label-shopify-build/': 'th-lime'}

def render_case_v3(pg, site, f):
    url = pg['meta']['url']; I = lambda t: inline(t, site, url)
    h1 = f['h1']; theme = CS_THEME[url]; photo, alt = CS_PHOTO[url]
    cr, bc = crumbs(url, h1, site, ('Case studies', '/case-studies/'))
    facts = [('Industry', f['industry'], 'briefcase')] + ([('Location', f['loc'], 'pin')] if f['loc'] else []) + [('Service', f['svc'], 'layers')]
    ft = ''.join('<li><span class="sv-ic">%s</span><div><small>%s</small><b>%s</b></div></li>' % (ic(i), k, I(v)) for k, v, i in facts)
    hero = '<section class="hero page-hero sv-hero cs2-hero" aria-labelledby="ph-h"><div class="wrap cs2-hero-grid"><div>%s<h1 id="ph-h">%s</h1><p class="updated">Last updated: %s</p><ul class="cs2-facts">%s</ul></div><figure class="ph cs2-ph"><img src="%s" alt="%s" width="760" height="608" loading="eager"></figure></div></section>' % (cr, esc(h1), UPDATED, ft, PH(photo), esc(alt))
    need_title = f['need_title']
    story = ('<section class="sec sv-sec cs2-story" aria-label="The story"><div class="wrap"><ol class="cs2-cards">'
             '<li class="c1"><span class="sv-ic">%s</span><h2>%s</h2><p>%s</p></li><li class="c2"><span class="sv-ic">%s</span><h2>What we did</h2><p>%s</p></li><li class="c3"><span class="sv-ic">%s</span><h2>Result</h2><p>%s</p></li></ol></div></section>') % (
        ic('alert'), esc(need_title), I(f['need']), ic('code'), I(f['did']), ic('chart'), I(f['res']))
    cta = f['cta']
    close = '<section class="closing" aria-labelledby="c-h"><div class="marquee" aria-hidden="true"><div>%s</div></div><div class="wrap closing-in"><div><h2 id="c-h">Want a result like this?</h2><p>Tell us what you need. We reply with a plan and a price you can review before you commit.</p></div><a class="big-btn" href="%s">%s</a></div></section>' % (''.join("<span>Let's talk</span>" for _ in range(4)), cta[1] if cta else '/contact/', esc(cta[0]) if cta else 'Talk to us')
    page = {'@type': 'WebPage', 'name': h1, 'url': SITE + url, 'isPartOf': {'@id': SITE + '/#website'}, 'publisher': {'@id': SITE + '/#organization'}}
    return wrap_main(hero + story + close, [bc, page], 'doc sv %s dk-ink' % theme)
