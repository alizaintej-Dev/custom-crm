"""Service page layout v2 for every service page. The layout of each section comes from the shape of the content
(steps, short cards, problems, warnings, tables, paragraphs). The hero artwork, colour theme and photos are set per page in CFG,
so no two service pages look alike. All wording comes from the owner's document; the hero cards use only the document's own terms."""
import re
from render import *
from service_v2 import ic, SPOT, sections_of, find, items

PH = lambda f: IMG + f + '.jpg'
KW_ICON = [(r'stock|inventory|warehouse|outlet|kitchen', 'box'), (r'complaint|ticket|case\b', 'ticket'), (r'camera|video|feed|footage', 'camera'),
           (r'alert|late|breach|safety|loss|unsafe|risk', 'alert'), (r'price|invoice|cost|fixed|quote', 'invoice'), (r'phone|mobile|app\b', 'phone'),
           (r'web|site\b|website|store|shopify', 'window'), (r'code|software|build|develop|stack|engineer', 'code'), (r'time|hour|deadline|service-level|sla|phase', 'clock'),
           (r'privacy|consent|secure|confiden|rules?\b|retention|ip\b|nda', 'lock'), (r'report|dashboard|chart|measure|record', 'chart'),
           (r'team|people|staff|recruit|candidate|founder|developer', 'team'), (r'plan|roadmap|scope|process', 'roadmap'), (r'launch|startup|sprint|pilot', 'rocket'),
           (r'relocat|region|country|offshore|office|site', 'pin'), (r'agency|agencies|brand|client', 'agency'), (r'review|human|judg|oversight', 'eye')]
CYCLE = ['check', 'layers', 'flag', 'briefcase', 'eye', 'list']

def pick_icon(t, i):
    for rx, n in KW_ICON:
        if re.search(rx, t, re.I): return n
    return CYCLE[i % len(CYCLE)]

# ---------------- hero cards (illustrative; only the owner's own terms)
def _label(): return '<small class="hc-ill">Illustrative example</small>'
def _chips(xs): return ''.join('<i>%s</i>' % esc(x) for x in xs)

def card(kind, **k):
    if kind == 'seats':
        rows = ''.join('<li><span class="hc-av">%s</span><b>%s</b><em>Monthly seat</em></li>' % (ic('person'), esc(n)) for n in k['names'])
        return '<div class="hc hc-seats"><h3>%s</h3><ul>%s</ul><span class="hc-add">%s Add a seat</span>%s</div>' % (esc(k['title']), rows, ic('plus'), _label())
    if kind == 'flow':
        steps = ''.join('<li><span>%s</span><b>%s</b></li>' % (ic(i), esc(t)) for i, t in k['steps'])
        return '<div class="hc hc-flow"><h3>%s</h3><ol>%s</ol>%s</div>' % (esc(k['title']), steps, _label())
    if kind == 'bars':
        rows = ''.join('<li><span>%s</span><div><b style="--w:%d%%"%s></b></div></li>' % (esc(n), w, ' class="low"' if low else '') for n, w, low in k['rows'])
        return '<div class="hc hc-bars"><h3>%s</h3><ul>%s</ul><span class="hc-flag">%s %s</span>%s</div>' % (esc(k['title']), rows, ic('alert'), esc(k['flag']), _label())
    if kind == 'tickets':
        cols = ''.join('<div><h4>%s</h4>%s</div>' % (esc(n), ''.join('<span class="tk%s">%s</span>' % (' late' if late else '', esc(t)) for t, late in tix)) for n, tix in k['cols'])
        return '<div class="hc hc-tickets"><h3>%s</h3><div class="hc-cols">%s</div>%s</div>' % (esc(k['title']), cols, _label())
    if kind == 'window':
        blocks = ''.join('<span class="wb%s"></span>' % (' on' if i == k.get('on', 1) else '') for i in range(k.get('n', 3)))
        phases = ''.join('<li class="%s"><i></i>%s</li>' % ('done' if i < k.get('done', 1) else '', esc(p)) for i, p in enumerate(k['phases']))
        phone = '<div class="hc-phone"><span></span><span></span><span class="on"></span></div>' if k.get('phone') else ''
        return '<div class="hc hc-window"><div class="hc-bar"><i></i><i></i><i></i></div><div class="hc-body"><div class="hc-side"></div><div class="hc-main"><div class="hc-blocks">%s</div><ul class="hc-phases">%s</ul></div></div>%s%s</div>' % (blocks, phases, phone, _label())
    if kind == 'feed':
        return ('<div class="hc hc-feed"><div class="hc-cam"><span class="hc-box"></span><span class="hc-tag">%s Flagged for review</span></div><div class="hc-row"><span>%s</span><b>%s</b></div>%s</div>') % (ic('camera'), ic('person'), esc(k['who']), _label())
    if kind == 'checklist':
        li = ''.join('<li>%s<span>%s</span></li>' % (ic('check'), esc(t)) for t in k['items'])
        return '<div class="hc hc-check"><h3>%s</h3><ul>%s</ul>%s</div>' % (esc(k['title']), li, _label())
    if kind == 'versus':
        return ('<div class="hc hc-versus"><div class="vs a"><span class="vs-ic">%s</span><h4>Manual</h4><p>%s</p></div><div class="vs-mid">vs</div><div class="vs b"><span class="vs-ic">%s</span><h4>AI-assisted</h4><p>%s</p></div>%s</div>') % (ic('person'), esc(k['a']), ic('camera'), esc(k['b']), _label())
    if kind == 'map':
        return ('<div class="hc hc-map"><h3>%s</h3><div class="hc-route"><span class="pin a">%s<b>%s</b></span><span class="line"></span><span class="pin b">%s<b>%s</b></span><span class="line short"></span><span class="dest">%s<b>%s</b></span></div>%s</div>') % (esc(k['title']), ic('pin'), esc(k['a']), ic('pin'), esc(k['b']), ic('window'), esc(k['dest']), _label())
    return ''

def pills_html(p): return '<ul class="sv-pills">%s</ul>' % ''.join('<li>%s</li>' % esc(x) for x in p)

# ---------------- per-page configuration
W = 'wide'
CFG = {
 '/hire-dedicated-developers/': dict(name='Hire dedicated developers', theme='th-sky', dark='cobalt', photo=('p-two-devs', 'Two developers working together at one laptop'),
    card=('seats', dict(title='Your dedicated team', names=['Developer', 'Developer', 'Developer'])), pills=['Monthly seats', 'They stay on our payroll', 'They work your hours'],
    band=('p-loft', 'Developers at their desks in a bright office', 'A dedicated development team is a group of engineers who work only on your product, for as long as you need them.'), feature=('p-dev-night', 'An engineer at a desk with code on screen'), faq=None),
 '/offshore-development/': dict(name='Offshore development', theme='th-lime', dark='ink', photo=None,
    card=('map', dict(title='Delivered from our offices', a='Karachi', b='Kuala Lumpur', dest='Your product')), pills=['Teams in Karachi and Kuala Lumpur', 'Monthly seats', 'Or a fixed-price product'],
    band=('p-team-table', 'A team gathered around a table with laptops', 'You can hire a team as monthly seats, or ask us to deliver a product for a fixed price.'), feature=('p-pros', 'Colleagues discussing a project in an office'), faq=('p-dev-night', 'An engineer working at a desk')),
 '/white-label-development/': dict(name='White-label development', theme='th-ink', dark='ink', photo=('p-three-laptop', 'Three colleagues reviewing work together on a laptop'),
    card=('flow', dict(title='Your brand stays on it', steps=[('agency', 'Your agency'), ('code', 'Virtej builds'), ('person', 'Your client')])), pills=['Fixed price agreed first', 'Your brand', 'You keep your margin'],
    band=('p-board', 'Two colleagues planning work on a wall of notes', 'You keep your client, your brand and your margin.'), feature=('p-notes', 'Colleagues pointing at notes on a wall'), faq=None),
 '/custom-software-development/': dict(name='Custom software development', theme='th-blue', dark='ink', photo=None,
    card=('window', dict(phases=['Scope', 'Build in phases', 'Hand over code you own'], done=1, n=3, on=1)), pills=['Fixed price', 'Built in phases', 'Code you own'],
    band=('p-notes', 'Colleagues pointing at notes on a wall', 'Custom software development means building an application around your own processes, instead of bending your business to fit a template.'), feature=('p-board', 'Two colleagues planning work on a wall of notes'), faq=('p-dev-night', 'An engineer working at a desk')),
 '/web-and-mobile-app-development/': dict(name='Web and mobile app development', theme='th-coral', dark='ink', photo=None,
    card=('window', dict(phases=['Scope and fixed price', 'Delivered in phases', 'The code is yours'], done=2, n=3, on=0, phone=True)), pills=['Fixed price', 'Delivered in phases', 'The code is yours'],
    band=None, feature=('p-dev-night', 'An engineer working at a desk with code on screen'), faq=('p-two-devs', 'Two developers at one laptop')),
 '/tech-placement/': dict(name='Tech placement and recruitment', theme='th-ink', dark='cobalt', photo=None,
    card=('flow', dict(title='From candidate to employer', steps=[('person', 'Screened'), ('pin', 'Relocation handled'), ('briefcase', 'Employer')])), pills=['Screened engineers', 'Relocation handled', 'Malaysia and Asia-Pacific'],
    band=('p-meeting-row', 'People seated in a row at a conference table', 'Our in-house recruiters find candidates in Pakistan and Bangladesh, we screen them, and we handle relocation.'), feature=('p-pros', 'Professionals discussing in an office'), faq=None),
 '/inventory-management-system/': dict(name='Inventory management system', theme='th-mint', dark='ink', photo=None,
    card=('bars', dict(title='Stock across outlets', rows=[('Outlet', 78, False), ('Kitchen', 52, False), ('Warehouse', 22, True), ('Outlet', 64, False)], flag='Low stock')), pills=['One live record of stock', 'Outlets, kitchens, warehouses', 'Beyond spreadsheets'],
    band=('p-warehouse', 'A warehouse worker holding a tablet between stock shelves', 'An inventory management system keeps one live record of stock across all your outlets, kitchens and warehouses.'), feature=None, faq=None),
 '/complaint-management-system/': dict(name='Complaint management system', theme='th-coral', dark='cobalt', photo=('p-support-agent', 'A customer support agent with a headset at a laptop'),
    card=('tickets', dict(title='Complaints by owner and deadline', cols=[('New', [('Complaint', False)]), ('Owned', [('Complaint', False), ('Complaint', True)]), ('Resolved', [('Complaint', False)])])), pills=['Every complaint in one place', 'Service-level alerts', 'Dashboards for managers'],
    band=('p-support-team', 'A customer support team at their desks', 'A complaint management system records every complaint in one place and tracks it until it is resolved.'), feature=None, faq=None),
 '/workplace-monitoring/': dict(name='Workplace monitoring', theme='th-ink', dark='ink', photo=None,
    card=('versus', dict(a='Trained people review live and recorded video', b='Software flags events for review')), pills=['Manual', 'AI-assisted', 'Or both, starting at one site'],
    band=('p-control-room', 'An operator monitoring screens in a control room', 'We start at one site, mapped to your own procedures.'), feature=('p-screens', 'An operator watching a wall of monitoring screens'), faq=None),
 '/workplace-monitoring/ai-assisted-monitoring/': dict(name='AI-assisted monitoring', theme='th-sky', dark='ink', photo=('p-security-room', 'A person watching a wall of camera feeds in a dark control room'),
    card=('feed', dict(who='A person reviews each flag')), pills=['Video analytics', 'A person reviews each flag', 'Adds coverage and speed'], band=None, feature=None, faq=None),
 '/workplace-monitoring/manual-monitoring/': dict(name='Manual monitoring', theme='th-lime', dark='cobalt', photo=('p-desk-night', 'An operator at a desk watching monitoring screens'),
    card=('checklist', dict(title='Trained people follow your procedures', items=['Watch live video', 'Review recorded video', 'Report what they see'])), pills=['Trained people', 'Your procedures', 'Judgment and context'], band=None, feature=None, faq=None),
 '/workplace-monitoring/ai-vs-manual-monitoring/': dict(name='AI vs manual monitoring', theme='th-blue', dark='ink', photo=None,
    card=('versus', dict(a='Judgment and context', b='Constant attention, same rules')), pills=['Manual', 'AI-assisted', 'Often best combined'], band=None, feature=None, faq=None),
 '/workplace-monitoring/privacy-and-compliance/': dict(name='Privacy and compliance', theme='th-mint', dark='ink', photo=None,
    card=('checklist', dict(title='Agreed in writing before go-live', items=['What is watched', 'Who can see it', 'How long records are kept'])), pills=['Runs openly', 'No covert monitoring', 'Agreed in writing'], band=None, feature=None, faq=None),
 '/startup-clinic/': dict(name='Startup Clinic', theme='th-lime', dark='ink', photo=None,
    card=('flow', dict(title='Start with a short paid sprint', steps=[('rocket', 'Discovery sprint'), ('roadmap', 'A clear plan'), ('team', 'Build and introductions')])), pills=['Short paid discovery sprint', 'Product development', 'Investor introductions'],
    band=('p-startup-wide', 'A small team working around a table with laptops', 'We start with a short paid discovery sprint, so you leave with a clear plan whether or not you continue with us.'), feature=('p-board', 'Colleagues planning on a wall of notes'), faq=None),
 '/outsourcing-ninja/': dict(name='Outsourcing Ninja (BPO)', theme='th-coral', dark='cobalt', photo=('p-backoffice', 'Two colleagues working through documents at a shared desk'),
    card=('flow', dict(title='Start small, expand on results', steps=[('list', 'One process'), ('rocket', 'Pilot'), ('layers', 'Expand when results hold')])), pills=['Start with one process', 'Run a pilot', 'Expand only when results hold'],
    band=('p-backoffice-wide', 'Colleagues working through documents at a shared desk', 'We start with one process, run a pilot, and expand only when the results hold.'), feature=None, faq=None),
}

# ---------------- section renderers
def head(h_vis, site, url, sid): return '<h2 id="%s-h" class="big">%s</h2>' % (sid, inline(h_vis, site, url))

def classify(h, blocks, state):
    kinds = [st for st, _ in blocks]; n = kinds.count('Compact'); tbl = 'Table' in kinds; paras = len(kinds) - n - (1 if tbl else 0)
    hl = h.lower()
    if tbl: return 'compare'
    if n >= 3 and re.search(r'^how |how to hire|how it works|how we start', hl): return 'steps'
    if n and re.search(r'problem|solve|removes|want to', hl): return 'problems'
    if n and re.search(r'terms|rules|covers|what it does|what we set up|what you get|what we ask|work we can take|examples', hl): return 'checksplit'
    if n and n <= 3: return 'persona'
    if n in (4, 5, 6):
        state['list'] = state.get('list', 0) + 1
        return 'bento' if state['list'] == 1 else ('icongrid' if state['list'] % 2 == 0 else 'checksplit')
    if paras:
        if re.search(r'not a fit|do not do|not promise|not offer', hl): return 'warn'
        if re.search(r'^who |who gets|who it|who we', hl): return 'audience'
        if re.search(r'proof|record|packaged|built|delivered', hl): return 'panel'
        if re.search(r'how we start|how a project starts', hl): return 'panel'
        if paras == 3: return 'tri'
        return 'split'
    return 'split'

def render_service(pg, site):
    url = pg['meta']['url']; cfg = CFG[url]; I = lambda t: inline(t, site, url)
    intro, secs, order = sections_of(pg)
    cr, bc = crumbs(url, cfg['name'], site, ('Services', '/services/'))
    meta = secs.get('_meta', [])
    btns = re.findall(r'\[([^\]]+)\]', meta[0][1]) if meta and meta[0][1].startswith('Buttons:') else []
    anchors = [(re.sub(r'\s*\[[^\]]+\]', '', k), slug(re.sub(r'\s*\[[^\]]+\]', '', k))) for k in order if k != '_meta']
    b1 = btns[0] if btns else 'Book a call'; b2 = btns[1] if len(btns) > 1 else None
    b2h = btn_target(b2, anchors, False) if b2 else None
    actions = '<a class="btn-dark" href="/contact/">%s</a>%s' % (esc(b1), ('<a class="btn-out" href="%s">%s</a>' % (b2h, esc(b2))) if b2 else '')
    # hero
    kind, kw = cfg['card']; art = card(kind, **kw)
    if cfg['photo']:
        vis = '<div class="sv-hero-vis"><figure class="ph sv-hero-ph"><img src="%s" alt="%s" width="640" height="800" loading="eager"></figure>%s<span class="sv-chip sv-chip-a">%s</span><span class="sv-blob" aria-hidden="true"></span></div>' % (PH(cfg['photo'][0]), esc(cfg['photo'][1]), art, esc(cfg['pills'][0]))
    else:
        vis = '<div class="sv-hero-vis sv-hero-art"><span class="sv-blob" aria-hidden="true"></span>%s<span class="sv-chip sv-chip-b">%s</span></div>' % (art, esc(cfg['pills'][-1]))
    lede = ''.join('<p class="lead">%s</p>' % I(t) if i == 0 else '<p class="lead-2">%s</p>' % I(t) for i, (st, t) in enumerate(intro))
    out = ['<section class="hero page-hero sv-hero" aria-labelledby="ph-h"><div class="wrap sv-hero-grid"><div class="sv-hero-copy">%s<h1 id="ph-h">%s</h1><p class="updated">Last updated: %s</p>%s<div class="actions">%s</div>%s</div>%s</div></section>' % (cr, esc(pg['h1']), UPDATED, lede, actions, pills_html(cfg['pills']), vis)]
    nav_items = [(re.sub(r'\s*\[[^\]]+\]', '', k), slug(re.sub(r'\s*\[[^\]]+\]', '', k))) for k in order if k != '_meta' and secs[k]]
    out.append('<nav class="doc-nav" aria-label="On this page"><div class="wrap"><ol>%s</ol></div></nav>' % ''.join('<li><a href="#%s">%s</a></li>' % (s, esc('FAQs' if re.match(r'questions', k, re.I) else k)) for k, s in nav_items))
    lds = [bc]; state = {}; band_done = False; sec_i = 0; first_split = True
    for k0 in order:
        if k0 == '_meta': continue
        blocks = secs[k0]
        k = re.sub(r'\s*\[[^\]]+\]', '', k0).strip(); sid = slug(k)
        if re.match(r'questions', k, re.I):
            if cfg.get('band') and not band_done:
                out.append(band(cfg['band'])); band_done = True
            qas = []
            for st, t in blocks: qas += split_qa(t)
            fh, fld = faq_html(qas, site, url, 'Questions'); lds.append(fld)
            if cfg.get('faq'):
                fh = fh.replace('<section class="sec faq" id="faq" aria-labelledby="faq-h"><div class="wrap faq-grid"><h2 id="faq-h" class="big">Questions</h2>', '<section class="sec faq sv-faq" id="faq" aria-labelledby="faq-h"><div class="wrap faq-grid"><div class="sv-faq-side"><h2 id="faq-h" class="big">Questions</h2><figure class="ph"><img src="%s" alt="%s" width="640" height="800" loading="lazy"></figure></div>' % (PH(cfg['faq'][0]), esc(cfg['faq'][1])))
            out.append(fh); continue
        typ = classify(k, blocks, state); sec_i += 1
        its = items(blocks); paras = [t for st, t in blocks if st not in ('Compact', 'Table')]
        H = head(k0, site, url, sid)
        if typ == 'steps':
            sp = []
            for i, t in enumerate(its):
                mm = re.match(r'^([^.]{3,70}\.)\s+(.+)$', t)
                title, body = (mm.group(1), mm.group(2)) if mm else (t, '')
                sp.append('<li><span class="sv-spot">%s</span><span class="sv-n">%d</span><h3>%s</h3><p>%s</p></li>' % (SPOT[(i + sec_i) % 8 + 1], i + 1, I(title.rstrip('.')), I(body)))
            out.append('<section class="sec sv-sec sv-how" id="%s" aria-labelledby="%s-h"><div class="wrap">%s<ol class="sv-steps n%d">%s</ol></div></section>' % (sid, sid, H, len(its), ''.join(sp)))
            if cfg.get('band') and not band_done and sec_i >= 2:
                out.append(band(cfg['band'])); band_done = True
        elif typ == 'persona':
            cards = ''.join('<article class="sv-persona p%d"><span class="sv-ic">%s</span><p>%s</p></article>' % (i % 3 + 1, ic(pick_icon(t, i)), I(t)) for i, t in enumerate(its))
            out.append('<section class="sec sv-sec sv-suits" id="%s" aria-labelledby="%s-h"><div class="wrap">%s<div class="sv-persona-grid n%d">%s</div></div></section>' % (sid, sid, H, len(its), cards))
        elif typ == 'bento':
            tiles = ''.join('<li class="t%d"><span class="sv-ic">%s</span><p>%s</p></li>' % (i + 1, ic(pick_icon(t, i)), I(t)) for i, t in enumerate(its))
            ph = cfg.get('feature')
            left = '<div>%s%s</div>' % (H, ('<figure class="ph sv-feature"><img src="%s" alt="%s" width="760" height="608" loading="lazy"></figure>' % (PH(ph[0]), esc(ph[1]))) if ph else '')
            out.append('<section class="sec sv-sec sv-get%s" id="%s" aria-labelledby="%s-h"><div class="wrap sv-get-grid%s">%s<ul class="sv-bento n%d">%s</ul></div></section>' % ('' if ph else ' nophoto', sid, sid, '' if ph else ' solo', left, len(its), tiles))
        elif typ == 'icongrid':
            cells = ''.join('<li><span class="sv-ic">%s</span><p>%s</p></li>' % (ic(pick_icon(t, i + 2)), I(t)) for i, t in enumerate(its))
            out.append('<section class="sec sv-sec sv-icongrid" id="%s" aria-labelledby="%s-h"><div class="wrap">%s<ul class="sv-ig">%s</ul></div></section>' % (sid, sid, H, cells))
        elif typ == 'problems':
            cells = ''.join('<li><span class="sv-ic">%s</span><p>%s</p></li>' % (ic('alert'), I(t)) for t in its)
            out.append('<section class="sec sv-sec sv-problems" id="%s" aria-labelledby="%s-h"><div class="wrap">%s<ul class="sv-pr">%s</ul></div></section>' % (sid, sid, H, cells))
        elif typ == 'checksplit':
            li = ''.join('<li>%s<span>%s</span></li>' % (ic('check'), I(t)) for t in its)
            out.append('<section class="sec sv-sec sv-checks" id="%s" aria-labelledby="%s-h"><div class="wrap sv-checks-grid"><div>%s</div><ul class="sv-cl">%s</ul></div></section>' % (sid, sid, H, li))
        elif typ == 'compare':
            tb = [t for st, t in blocks if st == 'Table'][0]; rows = [x.split('\x1f') for x in tb.split('\x1e')]; hd = rows[0]
            th = ''.join('<th scope="col"%s>%s</th>' % (' class="us"' if j == 1 else '', I(c) if c else '') for j, c in enumerate(hd))
            bd = ''.join('<tr><th scope="row">%s</th>%s</tr>' % (I(r[0]), ''.join('<td%s>%s</td>' % (' class="us"' if j == 0 else '', I(c)) for j, c in enumerate(r[1:]))) for r in rows[1:])
            out.append('<section class="sec sv-sec sv-compare" id="%s" aria-labelledby="%s-h"><div class="wrap">%s<div class="tbl-wrap sv-tbl" tabindex="0"><table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></div></section>' % (sid, sid, H, th, bd))
        elif typ == 'warn':
            out.append('<section class="sec sv-sec sv-warnsec" id="%s" aria-labelledby="%s-h"><div class="wrap"><article class="sv-notfit wide"><span class="sv-ic">%s</span><div><h2 id="%s-h">%s</h2>%s</div></article></div></section>' % (sid, sid, ic('x'), sid, inline(k0, site, url), ''.join('<p>%s</p>' % I(t) for t in paras)))
        elif typ == 'audience':
            out.append('<section class="sec sv-sec sv-audience" id="%s" aria-labelledby="%s-h"><div class="wrap"><div class="sv-aud"><span class="sv-ic">%s</span><div><h2 id="%s-h">%s</h2>%s</div></div></div></section>' % (sid, sid, ic('team'), sid, inline(k0, site, url), ''.join('<p>%s</p>' % I(t) for t in paras)))
        elif typ == 'panel':
            ico = 'rocket' if re.search(r'start', k, re.I) else 'chart'
            out.append('<section class="sec sv-sec sv-panelsec" id="%s" aria-labelledby="%s-h"><div class="wrap"><article class="sv-panel"><span class="sv-ic">%s</span><div><h2 id="%s-h">%s</h2>%s</div></article></div></section>' % (sid, sid, ic(ico), sid, inline(k0, site, url), ''.join('<p>%s</p>' % I(t) for t in paras)))
        elif typ == 'tri':
            cs = ''.join('<article><span class="sv-ic">%s</span><p>%s</p></article>' % (ic(pick_icon(t, i)), I(t)) for i, t in enumerate(paras))
            out.append('<section class="sec sv-sec sv-tri" id="%s" aria-labelledby="%s-h"><div class="wrap">%s<div class="sv-tri-grid">%s</div></div></section>' % (sid, sid, H, cs))
        else:  # split
            ph = cfg.get('feature') if (first_split and cfg.get('feature') and not state.get('feature_used')) else None
            if ph: state['feature_used'] = True
            first_split = False
            fig = ('<figure class="ph sv-split-ph"><img src="%s" alt="%s" width="760" height="608" loading="lazy"></figure>' % (PH(ph[0]), esc(ph[1]))) if ph else ''
            out.append('<section class="sec sv-sec sv-splitsec%s" id="%s" aria-labelledby="%s-h"><div class="wrap sv-split-grid"><div>%s%s</div>%s</div></section>' % (' hasph' if ph else '', sid, sid, H, ''.join('<p>%s</p>' % I(t) for t in paras), fig))
    if cfg.get('band') and not band_done: out.insert(len(out) - 1 if re.match(r'questions', order[-1], re.I) else len(out), band(cfg['band']))
    cta = [t for st, t in meta if t.startswith('Closing CTA:')]
    msg = re.sub(r'\s*\[[^\]]+\]\s*(→\s*\S+)?\s*$', '', cta[0][12:].strip()) if cta else 'Tell us what you need. We reply with a plan and a price you can review before you commit.'
    out.append('<section class="closing" aria-labelledby="c-h"><div class="marquee" aria-hidden="true"><div>%s</div></div><div class="wrap closing-in"><div><h2 id="c-h">%s</h2></div><a class="big-btn" href="/contact/">Book a call</a></div></section>' % (''.join("<span>Let's talk</span>" for _ in range(4)), inline(msg, site, url)))
    return wrap_main(''.join(out), lds, 'doc sv %s dk-%s' % (cfg['theme'], cfg['dark']))

def band(b):
    return '<section class="sv-band" aria-label="In practice"><figure class="ph sv-band-ph"><img src="%s" alt="%s" width="1600" height="667" loading="lazy"></figure><div class="wrap"><p class="sv-band-text">%s</p></div></section>' % (PH(b[0]), esc(b[1]), esc(b[2]))
