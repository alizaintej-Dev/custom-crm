#!/usr/bin/env python3
"""Builds one batch of Virtej pages.   Usage: python3 build_batch.py 1
Reads ../source/Virtej_website_content.docx, writes ../virtej-batch-N-<name>/ and a zip, and refreshes the shared files
(pages-inventory.csv, placeholders.csv, redirects, robots.txt.sample, llms.txt)."""
import sys, os, re, csv, json, shlex, shutil, zipfile
sys.path.insert(0, os.path.dirname(__file__))
from docparse import load
import render as R
from render import *
import extra_pages as X
import service_v2 as V2
import service_generic as SG
import pages_v3 as P3
V2_PAGES = {'/staff-augmentation/': V2.render_staff_aug}
for _u in SG.CFG: V2_PAGES[_u] = SG.render_service

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
THEME = os.path.join(ROOT, 'virtej')
pages = load(os.path.join(ROOT, 'source', 'Virtej_website_content.docx'))
site = Site(pages)
byurl = {p['meta']['url']: p for p in pages if p['meta']}
for _u, _m in X.META.items():
    byurl[_u] = {'kind': 'page', 'name': _m['name'], 'h1': _m['h1'], 'meta': {'url': _u, 'title': _m['title'], 'desc': _m['desc'], 'kw': _m['kw']}, 'rest': [], 'extra': _m}

def _urls(pred): return [p['meta']['url'] for p in pages if p['meta'] and pred(p['meta']['url'], p['kind'])]
BATCHES = {
 1: ('core', ['/', '/about/', '/contact/', '/services/', '/faq/', '/case-studies/'] + _urls(lambda u, k: k == 'case')),
 2: ('services', [u for u in _urls(lambda u, k: k == 'page') if u not in ('/', '/about/', '/contact/', '/services/', '/faq/', '/case-studies/') and not u.startswith(('/locations/', '/de/', '/nl/', '/es/'))]),
 4: ('resources-legal', ['/resources/'] + _urls(lambda u, k: k == 'post') + ['/privacy-policy/', '/terms/', '/cookie-policy/', '/thank-you/']),
 3: ('locations', ['/locations/'] + _urls(lambda u, k: k == 'page' and u.startswith(('/locations/', '/de/', '/nl/', '/es/')))),
}
PARENTS = {}  # url -> (label, url) for breadcrumbs
SERVICE_URLS = [u for u in byurl if u in ('/staff-augmentation/', '/hire-dedicated-developers/', '/offshore-development/', '/white-label-development/', '/custom-software-development/',
    '/web-and-mobile-app-development/', '/tech-placement/', '/inventory-management-system/', '/complaint-management-system/', '/workplace-monitoring/', '/startup-clinic/', '/outsourcing-ninja/')]

def schema_type(url, kind):
    if url.startswith('/resources/') and kind == 'post': return 'article'
    if kind == 'case' or url in ('/', '/about/', '/contact/', '/services/', '/faq/', '/case-studies/'): return 'off'
    if url in SERVICE_URLS or url.startswith('/workplace-monitoring/'): return 'service'
    if kind == 'post': return 'article'
    return 'off'

def theme_part(name):
    t = open(os.path.join(ROOT, 'tools', 'core', name + '.php')).read().split('?>', 1)[1]
    t = re.sub(r'<\?php.*?\?>', '/wp-admin/admin-post.php', t, flags=re.S)
    return t.replace('<!-- wp:html -->', '').replace('<!-- /wp:html -->', '').strip()

def add_crumbs(inner, name, url):
    cr, ld = crumbs(url, name, site)
    return inner.replace('<div class="wrap hero-inner">', '<div class="wrap hero-inner">' + cr, 1), ld

def entity(url, typ, name, extra=None):
    d = {'@type': typ, 'name': name, 'url': SITE + url, 'isPartOf': {'@id': SITE + '/#website'}, 'publisher': {'@id': SITE + '/#organization'}}
    if extra: d.update(extra)
    return d

def build_core(url):
    p = byurl[url]
    if url == '/':
        return wrap_main(theme_part('home'), [], 'home'), None
    if url == '/about/':
        inner, bc = add_crumbs(theme_part('about'), 'About', url)
        return wrap_main(inner, [bc, entity(url, 'AboutPage', 'About Virtej Technologies', {'about': {'@id': SITE + '/#organization'}})], 'doc'), None
    if url == '/contact/':
        inner, bc = add_crumbs(theme_part('contact'), 'Contact', url)
        return wrap_main(inner, [bc, entity(url, 'ContactPage', 'Contact Virtej Technologies')], 'doc'), None
    if url == '/services/':
        inner, bc = add_crumbs(theme_part('services'), 'Services', url)
        items = [('IT staff augmentation', '/staff-augmentation/'), ('Hire dedicated developers', '/hire-dedicated-developers/'), ('Offshore development', '/offshore-development/'),
                 ('Tech placement and recruitment', '/tech-placement/'), ('Custom software development', '/custom-software-development/'), ('Web and mobile app development', '/web-and-mobile-app-development/'),
                 ('Inventory management system', '/inventory-management-system/'), ('Complaint management system', '/complaint-management-system/'), ('White-label development', '/white-label-development/'),
                 ('Workplace monitoring', '/workplace-monitoring/'), ('Startup Clinic', '/startup-clinic/'), ('Outsourcing Ninja', '/outsourcing-ninja/')]
        lst = {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'url': SITE + u} for i, (n, u) in enumerate(items)]}
        return wrap_main(inner, [bc, entity(url, 'CollectionPage', 'Services', {'mainEntity': lst})], 'doc'), None
    if url == '/faq/':
        html_, n = render_faq_page(p, site)
        return html_, n
    if url == '/case-studies/':
        return build_case_hub(p), None
    if url == '/locations/':
        return build_loc_hub(p), None

CASE_CARDS = []
def build_case_hub(p):
    url = '/case-studies/'
    cases = [c for c in pages if c['kind'] == 'case']
    intro = [t for st, t in p['rest'] if st in ('FirstParagraph',)][:1]
    cr, bc = crumbs(url, 'Case studies', site)
    cards, items = [], []
    for i, c in enumerate(cases):
        raw = c['cs_raw'].replace('\n', ' ')
        h1 = re.match(r'^(.*?)\s+Industry:', raw).group(1).strip()
        ind = re.search(r'Industry:\s*(.*?)\s*·', raw).group(1)
        svc = re.search(r'Service:\s*(.*?)\s+The (?:need|problem)\.', raw).group(1)
        need = re.search(r'The (?:need|problem)\.\s*(.*?)\s+What we did\.', raw).group(1)
        u = c['meta']['url']
        ph, pa = P3.CS_PHOTO[u]
        cards.append('<a class="cs-card has-ph" href="%s"><figure class="ph"><img src="%s" alt="%s" width="760" height="608" loading="lazy"></figure><span class="tag-line">%s</span><h3>%s</h3><p>%s</p><span class="read">Read the case study</span></a>' % (u, P3.PH(ph), esc(pa), inline(ind, site, url), esc(h1), esc(need)))
        items.append({'@type': 'ListItem', 'position': i + 1, 'name': h1, 'url': SITE + u})
    hero = '<section class="hero page-hero doc-hero" aria-labelledby="ph-h"><div class="wrap hero-inner">%s<h1 id="ph-h">%s</h1><p class="updated">Last updated: %s</p>%s</div></section>' % (
        cr, esc(p['h1']), UPDATED, ''.join('<p class="lead">%s</p>' % inline(t, site, url) for t in intro))
    body = '<section class="sec" aria-label="Case studies"><div class="wrap"><div class="cs-grid">%s</div></div></section>' % ''.join(cards)
    closing = '<section class="closing" aria-labelledby="c-h"><div class="marquee" aria-hidden="true"><div>%s</div></div><div class="wrap closing-in"><div><h2 id="c-h">Want to speak to a past client?</h2><p>We can arrange a reference call. Tell us what you are looking for.</p></div><a class="big-btn" href="/contact/">Book a call</a></div></section>' % ''.join("<span>Our work</span>" for _ in range(4))
    return wrap_main(hero + body + closing, [bc, entity(url, 'CollectionPage', 'Case studies', {'mainEntity': {'@type': 'ItemList', 'itemListElement': items}})], 'doc')

def build_loc_hub(p):
    url = '/locations/'
    cr, bc = crumbs(url, 'Locations', site)
    paras = [t for st, t in p['rest']]
    langs = {'/de/': ('Deutsch', 'Deutschland'), '/nl/': ('Nederlands', 'Nederland'), '/es/': ('Español', 'España')}
    cards, items = [], []
    locs = [q for q in pages if q['meta'] and q['meta']['url'] in P3.COUNTRY]
    for i, q in enumerate(locs):
        u = q['meta']['url']; lg, nm = langs.get(u[:4], ('English', P3.COUNTRY[u]))
        lang_attr = ' lang="%s"' % u[1:3] if u[:4] in langs else ''
        cards.append('<a class="lc-card"%s href="%s">%s<span class="lc-lang">%s</span><span class="lc-body"><b>%s</b><p>%s</p></span><span class="lc-go" aria-hidden="true">&rarr;</span></a>' % (lang_attr, u, P3.lm_img(u), lg, esc(nm), esc(q['h1'])))
        items.append({'@type': 'ListItem', 'position': i + 1, 'name': nm, 'url': SITE + u})
    stats = '<ul class="lc-stats"><li><b>12</b><span>markets served</span></li><li><b>2</b><span>delivery offices: Karachi and Kuala Lumpur</span></li><li><b>3</b><span>languages: English, German, Dutch and Spanish</span></li></ul>'
    hero =     hero = '<section class="hero page-hero doc-hero" aria-labelledby="ph-h"><div class="wrap hero-inner">%s<h1 id="ph-h">%s</h1><p class="updated">Last updated: %s</p><p class="lead">%s</p>%s</div></section>' % (cr, esc(p['h1']), UPDATED, inline(paras[0], site, url), stats)
    body = '<section class="sec" aria-label="Markets"><div class="wrap"><div class="lc-grid">%s</div></div></section>' % ''.join(cards)
    closing = '<section class="closing" aria-labelledby="c-h"><div class="marquee" aria-hidden="true"><div>%s</div></div><div class="wrap closing-in"><div><h2 id="c-h">Not on the list?</h2><p>Tell us where you are. We will tell you how we would work with you.</p></div><a class="big-btn" href="/contact/">Book a call</a></div></section>' % ''.join("<span>Wherever you are</span>" for _ in range(4))
    return wrap_main(hero + body + closing, [bc, entity(url, 'CollectionPage', 'Locations', {'mainEntity': {'@type': 'ItemList', 'itemListElement': items}})], 'doc')

def case_fields(p):
    raw = re.sub(r'^.*?(?=Industry:)', '', p['cs_raw'].replace('\n', ' '), flags=re.S)
    f = R.CS_FIELDS.search(raw); d = f.groupdict()
    mh = re.match(r'^(.*?)\s+Industry:', p['cs_raw'].replace('\n', ' '))
    tail = d['res']; cta = None
    cm = re.search(r'\s*(\[[^\]]+\])\s*→\s*(\S+)\s*$', tail)
    if cm: cta = (cm.group(1).strip('[]'), cm.group(2)); tail = tail[:cm.start()]
    need_title = 'The need' if re.search(r'The need\.', raw) else 'The problem'
    return dict(h1=mh.group(1).strip(), industry=d['industry'], loc=d['loc'], svc=d['svc'], need=d['need'], did=d['did'], res=tail.strip(), cta=cta, need_title=need_title)

def build_page(url):
    p = byurl[url]
    if p['kind'] == 'case':
        return P3.render_case_v3(p, site, case_fields(p))
    if p['kind'] == 'post':
        return P3.render_post(p, site)
    if url in P3.COUNTRY:
        return P3.render_location(p, site)
    if url in V2_PAGES:
        return V2_PAGES[url](p, site)
    if 'extra' in p:
        return X.build(url, site)
    if p['kind'] == 'case':
        return render_case(p, site)[0]
    if url in ('/', '/about/', '/contact/', '/services/', '/faq/', '/case-studies/', '/locations/'):
        return build_core(url)[0]
    parent = PARENTS.get(url) or (('Services', '/services/') if url in SERVICE_URLS or url.startswith('/workplace-monitoring/') else None)
    lang = {'/de/': 'de', '/nl/': 'nl', '/es/': 'es'}.get(url[:4], 'en')
    if url.startswith(('/locations/', '/de/', '/nl/', '/es/')) and url != '/locations/': parent = (LANGS[lang].get('locs', 'Locations'), '/locations/')
    if p['kind'] == 'post': parent = ('Resources', '/resources/')
    inner, lds = render_doc(p, site, parent, lang, post=(p['kind'] == 'post'))
    return wrap_main(inner, lds, 'doc' if lang == 'en' else 'doc" lang="' + lang)

def post_title(p):
    return name_short(p['name'])

def write_batch(n):
    label, urls = BATCHES[n]
    out = os.path.join(ROOT, 'virtej-batch-%d-%s' % (n, label))
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(os.path.join(out, 'import', 'content'))
    cmds, tsv, rows = [], [], []
    for u in urls:
        p = byurl[u]
        html_ = build_page(u)
        fn = 'home' if u == '/' else u.strip('/').replace('/', '__')
        open(os.path.join(out, 'import', 'content', fn + '.html'), 'w').write(html_)
        m = p['meta']
        path = u.strip('/') or 'home'
        kw = re.sub(r'\s*\(.*\)\s*$', '', (m.get('kw') or '').strip())
        st = schema_type(u, p['kind'])
        robots = p.get('extra', {}).get('robots', '')
        is_post = p['kind'] == 'post'
        rows.append((u, m['title'], m['desc'], p['h1'] if p['kind'] != 'case' else re.match(r'^(.*?)\s+Industry:', p['cs_raw'].replace('\n', ' ')).group(1).strip(), kw, st))
        tsv.append('%s\t%s\t%s' % (path.split('/')[-1], kw, st))
        if is_post:
            cat = {'what-is-staff-augmentation': 'Staff augmentation', 'how-to-run-a-workplace-monitoring-pilot': 'Workplace monitoring', 'how-to-choose-a-white-label-development-partner': 'White-label'}.get(path.split('/')[-1], 'Guides')
            cmds.append('upsert_post %s %s %s %s %s %s %s %s' % tuple(shlex.quote(x) for x in (path.split('/')[-1], p['h1'], 'content/' + fn + '.html', m['title'], m['desc'], kw, st, cat)))
        else:
            cmds.append('upsert %s %s %s %s %s %s %s %s' % tuple(shlex.quote(x) for x in (path, post_title(p) if u != '/' else 'Home', 'content/' + fn + '.html', m['title'], m['desc'], kw, st, robots)))
    script = IMPORT_SH.replace('@@CALLS@@', '\n'.join(cmds)).replace('@@BATCH@@', 'Batch %d (%s)' % (n, label)).replace('@@FRONT@@', FRONT if n == 1 else '').replace('@@AFTER@@', AFTER if n == 4 else '')
    open(os.path.join(out, 'import', 'import-pages.sh'), 'w').write(script)
    open(os.path.join(out, 'seo-data.tsv'), 'w').write('\n'.join(tsv) + '\n')
    open(os.path.join(out, 'update-seo.sh'), 'w').write(SEO_SH)
    open(os.path.join(out, 'README.txt'), 'w').write(readme(n, label, urls))
    zp = out + '.zip'
    if os.path.exists(zp): os.remove(zp)
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
        for d, _, fs in os.walk(out):
            for f in fs:
                full = os.path.join(d, f); z.write(full, os.path.join(os.path.basename(out), os.path.relpath(full, out)))
    return rows

IMPORT_SH = r'''#!/usr/bin/env bash
# @@BATCH@@ for virtejtechnologies.com. Creates (or updates) each page with its content and the Rank Math title, description,
# focus keyword and schema type. Safe to run more than once. Run from the WordPress folder over SSH.
# Usage:  STATUS=publish bash import-pages.sh     (use STATUS=draft to review on staging first)
set -euo pipefail
STATUS="${STATUS:-publish}"
DIR="$(cd "$(dirname "$0")" && pwd)"

page_id() { wp post list --post_type=page --post_status=any --pagename="$1" --field=ID 2>/dev/null | head -1; }

# upsert <path> <post title> <content file> <title tag> <meta description> <focus keyword> <schema type> [noindex]
upsert() {
  local path="$1" title="$2" file="$3" ttag="$4" desc="$5" kw="$6" schema="$7" robots="${8:-}"
  local slug="${path##*/}" parent_path="" parent=0 id
  [[ "$path" == */* ]] && parent_path="${path%/*}"
  if [ -n "$parent_path" ]; then
    parent="$(page_id "$parent_path")"
    if [ -z "$parent" ]; then
      parent="$(wp post create --post_type=page --post_status=draft --post_title="${parent_path##*/}" --post_name="${parent_path##*/}" --porcelain)"
      echo "  created draft parent stub: $parent_path"
    fi
  fi
  id="$(page_id "$path")"
  if [ -n "$id" ]; then
    wp post update "$id" "$DIR/$file" --post_title="$title" --post_status="$STATUS" >/dev/null
    echo "updated  $path"
  else
    id="$(wp post create "$DIR/$file" --post_type=page --post_status="$STATUS" --post_title="$title" --post_name="$slug" --post_parent="$parent" --porcelain)"
    echo "created  $path"
  fi
  wp post meta update "$id" rank_math_title "$ttag" >/dev/null
  wp post meta update "$id" rank_math_description "$desc" >/dev/null
  [ -n "$kw" ] && wp post meta update "$id" rank_math_focus_keyword "$kw" >/dev/null
  wp post meta update "$id" rank_math_rich_snippet "$schema" >/dev/null
  [ "$robots" = "noindex" ] && wp post meta update "$id" rank_math_robots '["noindex"]' --format=json >/dev/null
  echo "$id" > "/tmp/virtej-id-${path//\//__}"
}

# upsert_post <slug> <post title> <content file> <title tag> <meta description> <focus keyword> <schema type> <category>
upsert_post() {
  local slug="$1" title="$2" file="$3" ttag="$4" desc="$5" kw="$6" schema="$7" cat="$8" id catid
  wp term create category "$cat" >/dev/null 2>&1 || true
  catid="$(wp term list category --name="$cat" --field=term_id | head -1)"
  id="$(wp post list --post_type=post --post_status=any --name="$slug" --field=ID 2>/dev/null | head -1)"
  if [ -n "$id" ]; then
    wp post update "$id" "$DIR/$file" --post_title="$title" --post_status="$STATUS" >/dev/null; echo "updated  post $slug"
  else
    id="$(wp post create "$DIR/$file" --post_type=post --post_status="$STATUS" --post_title="$title" --post_name="$slug" --post_category="$catid" --porcelain)"; echo "created  post $slug"
  fi
  wp post meta update "$id" rank_math_title "$ttag" >/dev/null
  wp post meta update "$id" rank_math_description "$desc" >/dev/null
  [ -n "$kw" ] && wp post meta update "$id" rank_math_focus_keyword "$kw" >/dev/null
  wp post meta update "$id" rank_math_rich_snippet "$schema" >/dev/null
}

wp option update blogname "Virtej Technologies" >/dev/null
@@CALLS@@
@@FRONT@@
@@AFTER@@
echo "Done. Next: set the permalink structure, check Rank Math, upload the images, and replace the yellow placeholder notes."
'''
AFTER = '''# posts live under /resources/ and the Resources page is a normal page that lists them
wp rewrite structure "/resources/%postname%/" --hard'''
FRONT = '''# front page
wp option update show_on_front page
wp option update page_on_front "$(cat /tmp/virtej-id-home)"
wp rewrite structure "/%postname%/" --hard
wp theme activate virtej'''

SEO_SH = r'''#!/usr/bin/env bash
# Sets the focus keyword and schema type on each page from seo-data.tsv. Titles, descriptions and content are not touched.
# Run from the WordPress folder:  bash update-seo.sh
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
ok=0; miss=0
while IFS=$'\t' read -r slug kw schema; do
  [ -z "$slug" ] && continue
  id=$(wp post list --post_type=page,post --post_status=any --name="$slug" --field=ID 2>/dev/null | head -1)
  if [ -z "$id" ]; then echo "NOT FOUND: $slug"; miss=$((miss+1)); continue; fi
  [ -n "$kw" ] && wp post meta update "$id" rank_math_focus_keyword "$kw" >/dev/null 2>&1
  [ -n "$schema" ] && wp post meta update "$id" rank_math_rich_snippet "$schema" >/dev/null 2>&1
  echo "ok: $slug  keyword='$kw'  schema='${schema:-default}'"
  ok=$((ok+1))
done < "$HERE/seo-data.tsv"
echo "Done. Updated $ok pages, $miss not found."
'''

def readme(n, label, urls):
    return ('Virtej Technologies, batch %d: %s\n\nPages in this batch (%d):\n%s\n\nHow to install (staging first):\n'
            '1. Install and activate the Virtej theme (virtej-theme.zip), then install the plugins: Rank Math SEO and a form/SMTP plugin.\n'
            '2. Upload this folder to the server, open an SSH terminal in the WordPress folder and run:  STATUS=draft bash virtej-batch-%d-%s/import/import-pages.sh\n'
            '3. Check the pages, then run it again with STATUS=publish (or publish them in the dashboard).\n'
            '4. Yellow notes on the pages are open items. The full list is in placeholders.csv.\n') % (n, label, len(urls), '\n'.join('  ' + u for u in urls), n, label)

def shared(all_rows):
    # pages-inventory.csv in the same columns as the Virtechion package, plus the batch.
    with open(os.path.join(ROOT, 'pages-inventory.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['url', 'type', 'template', 'title tag', 'title length', 'meta description', 'meta length', 'h1', 'robots', 'schema', 'category', 'batch', 'focus keyword'])
        for b, rows in sorted(all_rows.items()):
            for (u, t, d, h1, kw, st) in rows:
                typ = 'post' if u.startswith('/resources/') and u != '/resources/' else 'page'
                sch = {'off': 'WebPage + BreadcrumbList', 'service': 'Service + BreadcrumbList', 'article': 'Article + BreadcrumbList'}[st]
                if u == '/': sch = 'WebSite + Organization (theme)'
                if u == '/faq/': sch = 'FAQPage + BreadcrumbList'
                if u == '/about/': sch = 'AboutPage + BreadcrumbList'
                if u == '/contact/': sch = 'ContactPage + BreadcrumbList'
                if u in ('/services/', '/case-studies/'): sch = 'CollectionPage + ItemList + BreadcrumbList'
                w.writerow([u, typ, 'page' if typ == 'page' else 'single', t, len(t), d, len(d), h1, 'index, follow', sch, '', b, kw])
    with open(os.path.join(ROOT, 'placeholders.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['page', 'placeholder (fill in or remove the line)'])
        seen = set()
        for u, t in R.PH:
            k = (u, t.lower())
            if k in seen: continue
            seen.add(k); w.writerow([u, t])
        for g in GLOBAL_PH: w.writerow(g)

GLOBAL_PH = [
    ('site-wide', 'public email address (footer, Contact page, schema)'),
    ('site-wide', 'public phone number (footer, Contact page, schema)'),
    ('site-wide', 'sameAs profile links (LinkedIn and others) for the Organization schema'),
    ('/about/', 'founding year'),
    ('/about/', 'portrait and LinkedIn link for the leadership card'),
    ('/contact/', 'reply time promise (for example, within one business day)'),
    ('/contact/', 'Fluent Forms: build the contact form (see fluent-forms-contact-form.md) and put its ID in the [fluentform id="1"] shortcode on the Contact page'),
]

def static_files():
    open(os.path.join(ROOT, 'robots.txt.sample'), 'w').write('''# Sample robots.txt for virtejtechnologies.com. Edit under Rank Math, General Settings, Edit robots.txt.
User-agent: *
Allow: /
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php

# AI search crawlers the owner wants to be cited by
User-agent: OAI-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: ClaudeBot
Allow: /

Sitemap: https://virtejtechnologies.com/sitemap_index.xml
''')
    # Old sitemap listed 14 URLs and only the homepage loaded. The old site also linked to a dead Odoo page.
    open(os.path.join(ROOT, 'redirects.csv'), 'w').write('old url,new url (301),why\n/products/odoo-erp/,/services/,Odoo is no longer offered; the old link was already dead\n')
    open(os.path.join(ROOT, 'redirects-rank-math.txt'), 'w').write('Rank Math, Redirections, Import: choose CSV and use redirects.csv (source, destination, type 301).\nTest every line one by one. No redirect may point at another redirect.\nAdd any other old URLs you find in Google Search Console, Coverage report.\n')
    open(os.path.join(ROOT, 'media-needed.txt'), 'w').write('Photos in assets/img/photos are free stock images from Pexels (commercial use, no credit needed). Replace with real team and office photos when you have them: keep the same file names and the theme picks them up.\nAdd a portrait for the founder on the About page.\nUpload the logo as the Rank Math / site logo so the Organization schema can use it.\n')

LLMS = '''# Virtej Technologies

> Virtej Technologies supplies dedicated software engineers and builds custom software from offices in Karachi, Pakistan and Kuala Lumpur, Malaysia. US and Canadian contracts are signed through Virtechion Inc., Humble, Texas.

## Services
- [IT staff augmentation](https://virtejtechnologies.com/staff-augmentation/): a full-time engineer inside your team, on Virtej payroll, for a monthly seat price. No placement fee.
- [Hire dedicated developers](https://virtejtechnologies.com/hire-dedicated-developers/)
- [Offshore development](https://virtejtechnologies.com/offshore-development/)
- [White-label development](https://virtejtechnologies.com/white-label-development/)
- [Custom software development](https://virtejtechnologies.com/custom-software-development/)
- [Web and mobile app development](https://virtejtechnologies.com/web-and-mobile-app-development/)
- [Tech placement and recruitment](https://virtejtechnologies.com/tech-placement/)
- [Inventory management system](https://virtejtechnologies.com/inventory-management-system/)
- [Complaint management system](https://virtejtechnologies.com/complaint-management-system/)
- [Workplace monitoring](https://virtejtechnologies.com/workplace-monitoring/)

## Company
- [About](https://virtejtechnologies.com/about/)
- [FAQ](https://virtejtechnologies.com/faq/)
- [Case studies](https://virtejtechnologies.com/case-studies/)
- [Contact](https://virtejtechnologies.com/contact/)
'''

if __name__ == '__main__':
    nums = [int(a) for a in sys.argv[1:]] or [1]
    state = os.path.join(os.path.dirname(__file__), 'inventory-state.json')
    saved = json.load(open(state)) if os.path.exists(state) else {}
    for n in nums:
        rows = write_batch(n)
        saved[str(n)] = rows
        print('batch', n, 'pages:', len(rows))
    json.dump(saved, open(state, 'w'))
    shared({int(k): [tuple(r) for r in v] for k, v in saved.items()})
    static_files()
    open(os.path.join(ROOT, 'llms.txt'), 'w').write(LLMS)
