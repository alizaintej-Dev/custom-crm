"""Service page layout, version 2: a different section type for each part of the page, illustrations, photos
and a light/dark rhythm. Content comes from the owner's document; only layout and artwork are added here."""
import re
from render import *

def ic(name):
    P = {
     'team': '<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M2.5 19c0-3.3 2.5-5.5 5.5-5.5s5.5 2.2 5.5 5.5M14.5 14.2c.8-.3 1.6-.4 2.5-.4 2.6 0 4.5 1.9 4.5 4.7"/>',
     'agency': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M7 9h6M7 12h10"/>',
     'roadmap': '<path d="M4 18V6m0 0l4 2-4 2M4 6l8-2 8 2v6l-8 2-8-2"/><path d="M12 14v6"/>',
     'person': '<circle cx="12" cy="8" r="3.6"/><path d="M4.5 20c.6-4 3.6-6 7.5-6s6.9 2 7.5 6"/>',
     'shield': '<path d="M12 3l7.5 3v5.5c0 4.6-3.1 7.9-7.5 9.5-4.4-1.6-7.5-4.9-7.5-9.5V6L12 3z"/><path d="M8.7 12.2l2.2 2.2 4.4-4.6"/>',
     'code': '<path d="M8.5 7.5L4 12l4.5 4.5M15.5 7.5L20 12l-4.5 4.5M13.5 5.5l-3 13"/>',
     'invoice': '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2V3z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
     'doc': '<path d="M7 3h7l4 4v14H7V3z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
     'x': '<circle cx="12" cy="12" r="9"/><path d="M8.7 8.7l6.6 6.6M15.3 8.7l-6.6 6.6"/>',
     'plus': '<path d="M12 5v14M5 12h14"/>',
    }
    return '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % P[name]

SPOT = {
 1: '<svg viewBox="0 0 120 84" aria-hidden="true"><rect x="22" y="8" width="62" height="70" rx="8" fill="#fff"/><rect x="32" y="20" width="30" height="6" rx="3" fill="#2314D0"/><rect x="32" y="34" width="42" height="5" rx="2.5" fill="#cfd4e4"/><rect x="32" y="45" width="36" height="5" rx="2.5" fill="#cfd4e4"/><rect x="32" y="56" width="24" height="9" rx="4.5" fill="#D4FF3F"/><circle cx="92" cy="58" r="16" fill="#4CA5DB"/><path d="M84 58l6 6 11-12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 2: '<svg viewBox="0 0 120 84" aria-hidden="true"><rect x="8" y="22" width="40" height="52" rx="8" fill="#fff" opacity=".5"/><rect x="72" y="22" width="40" height="52" rx="8" fill="#fff" opacity=".5"/><rect x="30" y="8" width="60" height="68" rx="9" fill="#fff"/><circle cx="60" cy="32" r="10" fill="#2314D0"/><path d="M42 62c2-9 9-13 18-13s16 4 18 13" fill="#4CA5DB"/><rect x="42" y="66" width="36" height="5" rx="2.5" fill="#D4FF3F"/></svg>',
 3: '<svg viewBox="0 0 120 84" aria-hidden="true"><rect x="14" y="12" width="92" height="64" rx="9" fill="#fff"/><rect x="14" y="12" width="92" height="18" rx="9" fill="#2314D0"/><rect x="14" y="22" width="92" height="8" fill="#2314D0"/><circle cx="32" cy="21" r="3" fill="#D4FF3F"/><circle cx="43" cy="21" r="3" fill="#fff" opacity=".6"/><rect x="26" y="40" width="22" height="14" rx="4" fill="#cfd4e4"/><rect x="54" y="40" width="22" height="14" rx="4" fill="#D4FF3F"/><rect x="82" y="40" width="16" height="14" rx="4" fill="#cfd4e4"/><path d="M58 47l4 4 7-8" fill="none" stroke="#101114" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><rect x="26" y="60" width="50" height="5" rx="2.5" fill="#cfd4e4"/></svg>',
 4: '<svg viewBox="0 0 120 84" aria-hidden="true"><rect x="16" y="46" width="30" height="26" rx="7" fill="#fff"/><rect x="45" y="30" width="30" height="42" rx="7" fill="#fff"/><rect x="74" y="12" width="30" height="60" rx="7" fill="#D4FF3F"/><circle cx="31" cy="54" r="4" fill="#2314D0"/><circle cx="60" cy="38" r="4" fill="#2314D0"/><circle cx="89" cy="20" r="4" fill="#2314D0"/><circle cx="96" cy="12" r="11" fill="#2314D0"/><path d="M96 7v10M91 12h10" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',
}

OVERLAP = ('<svg class="overlap" viewBox="0 0 520 250" role="img" aria-label="Your working day and the Virtej engineers\' working day, with the overlap hours highlighted">'
 '<text x="0" y="22" class="ol">Your team\'s day</text><rect x="0" y="32" width="520" height="34" rx="17" fill="#e8ebf4"/><rect x="40" y="32" width="300" height="34" rx="17" fill="#101114"/>'
 '<text x="0" y="104" class="ol">Virtej engineers\' day</text><rect x="0" y="114" width="520" height="34" rx="17" fill="#e8ebf4"/><rect x="190" y="114" width="300" height="34" rx="17" fill="#2314D0"/>'
 '<rect x="190" y="26" width="150" height="128" rx="14" fill="#D4FF3F" opacity=".55"/><rect x="190" y="32" width="150" height="34" rx="17" fill="#101114" opacity=".95"/><rect x="190" y="114" width="150" height="34" rx="17" fill="#2314D0"/>'
 '<text x="265" y="190" text-anchor="middle" class="ol b">Overlap hours</text><text x="265" y="212" text-anchor="middle" class="ol">agreed before you start</text>'
 '<path d="M265 160v14" stroke="#101114" stroke-width="2" stroke-linecap="round"/></svg>')

def seat_card():
    return ('<div class="seat-card" aria-label="Illustrative example of an engineering seat"><div class="sc-top"><span class="sc-av">%s</span><div><b>Software engineer</b><small>Full time &middot; on Virtej payroll</small></div></div>'
            '<div class="sc-skills"><i>Oracle PL/SQL</i><i>.NET</i><i>Java</i><i>AI and data</i></div>'
            '<div class="sc-join"><span></span>Joins your stand-ups, repository and tools</div><small class="sc-ill">Illustrative example</small></div>') % ic('person')

def sections_of(pg):
    rest = pg['rest']; intro, secs, cur = [], {}, None
    order = []
    for st, t in rest:
        if st == 'Heading3':
            cur = re.sub(r'\s*\[[^\]]+\]', '', t).strip(); secs[cur] = []; order.append(cur); continue
        if t.startswith(('Buttons:', 'Closing CTA:')): 
            secs.setdefault('_meta', []).append((st, t)); continue
        (secs[cur] if cur else intro).append((st, t))
    return intro, secs, order

def find(secs, rx):
    for k in secs:
        if re.search(rx, k, re.I): return k
    return None

def items(blocks):
    return [t for st, t in blocks if st == 'Compact']

def render_staff_aug(pg, site):
    url, name = pg['meta']['url'], 'IT staff augmentation'
    intro, secs, order = sections_of(pg)
    cr, bc = crumbs(url, name, site, ('Services', '/services/'))
    I = lambda t: inline(t, site, url)
    lede = intro[0][1]
    # ---------- hero
    hero = ('<section class="hero page-hero sv-hero" aria-labelledby="ph-h"><div class="wrap sv-hero-grid"><div class="sv-hero-copy">%s<h1 id="ph-h">%s</h1><p class="updated">Last updated: %s</p><p class="lead">%s</p>'
            '<div class="actions"><a class="btn-dark" href="/contact/">Book a call</a><a class="btn-out" href="#how-a-seat-works">See how a seat works</a></div>'
            '<ul class="sv-pills"><li>On Virtej payroll</li><li>No placement fee</li><li>You interview every engineer</li></ul></div>'
            '<div class="sv-hero-vis"><figure class="ph sv-hero-ph"><img src="%ssvc-hero.jpg" alt="A software engineer at a desk with two screens of code" width="760" height="950" loading="eager"></figure>%s'
            '<span class="sv-chip sv-chip-a">No placement fee</span><span class="sv-blob" aria-hidden="true"></span></div></div></section>') % (cr, esc(pg['h1']), UPDATED, I(lede), IMG, seat_card())
    nav_items = [(k, slug(k)) for k in order if k != '_meta' and secs[k]]
    nav = '<nav class="doc-nav" aria-label="On this page"><div class="wrap"><ol>%s</ol></div></nav>' % ''.join('<li><a href="#%s">%s</a></li>' % (s, esc('FAQs' if re.match(r'questions', k, re.I) else k)) for k, s in nav_items)
    out = [hero, nav]
    # ---------- who this suits: three personas
    k = find(secs, r'who this suits'); persona_icons = ['team', 'agency', 'roadmap']
    if k:
        cards = ''.join('<article class="sv-persona p%d"><span class="sv-ic">%s</span><p>%s</p></article>' % (i + 1, ic(persona_icons[i % 3]), I(t)) for i, t in enumerate(items(secs[k])))
        out.append('<section class="sec sv-sec sv-suits" id="%s" aria-labelledby="%s-h"><div class="wrap"><h2 id="%s-h" class="big">%s</h2><div class="sv-persona-grid">%s</div></div></section>' % (slug(k), slug(k), slug(k), esc(k), cards))
    # ---------- what you get: bento with icons and a photo
    k = find(secs, r'what you get')
    if k:
        its = items(secs[k]); icons = ['person', 'shield', 'code', 'invoice', 'doc']
        tiles = ''.join('<li class="t%d"><span class="sv-ic">%s</span><p>%s</p></li>' % (i + 1, ic(icons[i % 5]), I(t)) for i, t in enumerate(its))
        out.append('<section class="sec sv-sec sv-get" id="%s" aria-labelledby="%s-h"><div class="wrap sv-get-grid"><div><h2 id="%s-h" class="big">%s</h2><figure class="ph sv-feature"><img src="%ssvc-feature.jpg" alt="An engineer working at a desk with code on screen" width="760" height="608" loading="lazy"></figure></div><ul class="sv-bento">%s</ul></div></section>' % (slug(k), slug(k), slug(k), esc(k), IMG, tiles))
    # ---------- how a seat works: dark, illustrated steps
    k = find(secs, r'how a seat works')
    if k:
        steps = []
        for i, t in enumerate(items(secs[k])):
            mm = re.match(r'^([^.]{3,60}\.)\s+(.+)$', t)
            title, body = (mm.group(1), mm.group(2)) if mm else (t, '')
            steps.append('<li><span class="sv-spot">%s</span><span class="sv-n">%d</span><h3>%s</h3><p>%s</p></li>' % (SPOT[i + 1], i + 1, I(title.rstrip('.')), I(body)))
        out.append('<section class="sec sv-sec sv-how" id="how-a-seat-works" aria-labelledby="how-h"><div class="wrap"><h2 id="how-h" class="big">%s</h2><ol class="sv-steps">%s</ol></div></section>' % (esc(k), ''.join(steps)))
    # ---------- photo band
    out.append('<section class="sv-band" aria-label="Staff augmentation in practice"><figure class="ph sv-band-ph"><img src="%ssvc-band.jpg" alt="Two colleagues planning work on a wall of sticky notes" width="1600" height="667" loading="lazy"></figure><div class="wrap"><p class="sv-band-text">Each engineer works full time inside your team, stays on our payroll, and costs you a monthly seat price.</p></div></section>' % IMG)
    # ---------- comparison
    k = find(secs, r'compared')
    if k:
        tb = [t for st, t in secs[k] if st == 'Table'][0]
        rows = [x.split('\x1f') for x in tb.split('\x1e')]; head = rows[0]
        th = ''.join('<th scope="col"%s>%s</th>' % (' class="us"' if j == 1 else '', I(c) if c else '') for j, c in enumerate(head))
        body = ''.join('<tr><th scope="row">%s</th>%s</tr>' % (I(r[0]), ''.join('<td%s>%s</td>' % (' class="us"' if j == 0 else '', I(c)) for j, c in enumerate(r[1:]))) for r in rows[1:])
        out.append('<section class="sec sv-sec sv-compare" id="%s" aria-labelledby="%s-h"><div class="wrap"><h2 id="%s-h" class="big">%s</h2><div class="tbl-wrap sv-tbl" tabindex="0"><table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></div></section>' % (slug(k), slug(k), slug(k), esc(k), th, body))
    # ---------- working hours with overlap diagram
    k = find(secs, r'working hours')
    if k:
        paras = ''.join('<p>%s</p>' % I(t) for st, t in secs[k])
        out.append('<section class="sec sv-sec sv-hours" id="%s" aria-labelledby="%s-h"><div class="wrap sv-hours-grid"><div><h2 id="%s-h" class="big">%s</h2>%s</div><div class="sv-diagram">%s</div></div></section>' % (slug(k), slug(k), slug(k), esc(k), paras, OVERLAP))
    # ---------- not a fit + who signs
    kf, ks = find(secs, r'not a fit'), find(secs, r'who signs')
    if kf or ks:
        left = ''
        if kf:
            left = '<article class="sv-notfit"><span class="sv-ic">%s</span><h2 id="%s-h">%s</h2><p>%s</p></article>' % (ic('x'), slug(kf), esc(kf), I(' '.join(t for st, t in secs[kf])))
        right = ''
        if ks:
            right = ('<article class="sv-sign" id="%s"><h2 id="%s-h">%s</h2><ul><li><span>US and Canadian clients</span><b>Virtechion Inc.</b></li><li><span>Everyone else</span><b>Virtej Technologies</b></li></ul></article>') % (slug(ks), slug(ks), esc(ks))
        out.append('<section class="sec sv-sec sv-two" id="%s" aria-label="Fit and contract"><div class="wrap sv-two-grid">%s%s</div></section>' % (slug(kf or ks), left, right))
    # ---------- FAQ with photo
    k = find(secs, r'^questions')
    lds = [bc]
    if k:
        qas = []
        for st, t in secs[k]: qas += split_qa(t)
        fh, fld = faq_html(qas, site, url, 'Questions'); lds.append(fld)
        fh = fh.replace('<section class="sec faq" id="faq" aria-labelledby="faq-h"><div class="wrap faq-grid"><h2 id="faq-h" class="big">Questions</h2>',
                        '<section class="sec faq sv-faq" id="faq" aria-labelledby="faq-h"><div class="wrap faq-grid"><div class="sv-faq-side"><h2 id="faq-h" class="big">Questions</h2><figure class="ph"><img src="%ssvc-faq.jpg" alt="An engineer with headphones working at a desk" width="640" height="800" loading="lazy"></figure></div>' % IMG)
        out.append(fh)
    cta = [t for st, t in secs.get('_meta', []) if t.startswith('Closing CTA:')]
    msg = re.sub(r'\s*\[[^\]]+\]\s*$', '', cta[0][12:].strip()) if cta else 'Tell us the role. We reply with profiles and a seat price.'
    out.append('<section class="closing" aria-labelledby="c-h"><div class="marquee" aria-hidden="true"><div>%s</div></div><div class="wrap closing-in"><div><h2 id="c-h">%s</h2></div><a class="big-btn" href="/contact/">Book a call</a></div></section>' % (''.join("<span>Let's talk</span>" for _ in range(4)), esc(msg)))
    return wrap_main(''.join(out), lds, 'doc sv')
