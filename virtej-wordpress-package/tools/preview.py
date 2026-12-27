#!/usr/bin/env python3
"""Builds a clickable multi-page preview (plain HTML files) from the batch content, for checking before install."""
import re, os, glob, base64, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
THEME = os.path.join(ROOT, 'virtej')
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/virtej-preview'
os.makedirs(OUT, exist_ok=True)
import shutil
shutil.rmtree(os.path.join(OUT, 'assets'), ignore_errors=True)
shutil.copytree(os.path.join(THEME, 'assets'), os.path.join(OUT, 'assets'))
import time
VER = str(int(time.time()))
css = open(os.path.join(THEME, 'assets/css/site.css')).read()
def ff(fam, w, file): return '@font-face{font-family:"%s";font-weight:%s;font-display:swap;src:url(../fonts/%s) format("woff2")}\n' % (fam, w, file)
css = ff('Unbounded', '200 900', 'unbounded.woff2') + ff('Hanken Grotesk', '100 900', 'hanken.woff2') + css
open(os.path.join(OUT, 'assets/css/preview.css'), 'w').write(css)
js = open(os.path.join(THEME, 'assets/js/site.js')).read().replace("'/contact/?need='", "'contact.html?need='")
open(os.path.join(OUT, 'assets/js/preview.js'), 'w').write(js)
header = open(os.path.join(THEME, 'parts/header.html')).read(); footer = open(os.path.join(THEME, 'parts/footer.html')).read()
files = {}
for d in sorted(glob.glob(os.path.join(ROOT, 'virtej-batch-*'))):
    if not os.path.isdir(d): continue
    for f in glob.glob(os.path.join(d, 'import/content/*.html')):
        base = os.path.basename(f)[:-5]
        url = '/' if base == 'home' else '/' + base.replace('__', '/') + '/'
        files[url] = f
import json
_inv = json.load(open(os.path.join(ROOT, 'tools', 'inventory-state.json')))
_posts = [r for rows in _inv.values() for r in rows if r[0].startswith('/resources/') and r[0] != '/resources/']
def _cards(_m=None):
    cat = {'/resources/what-is-staff-augmentation/': ('staff-augmentation', 'Staff augmentation'), '/resources/how-to-run-a-workplace-monitoring-pilot/': ('workplace-monitoring', 'Workplace monitoring'), '/resources/how-to-choose-a-white-label-development-partner/': ('white-label', 'White-label')}
    return '<div class="rs-grid">' + ''.join('<a class="rs-card%s cat-%s" href="%s"><span class="rs-cat">%s</span><h3>%s</h3><p>%s</p><span class="read">Read the guide</span></a>' % (' rs-feature' if i == 0 else '', cat[r[0]][0], r[0], cat[r[0]][1], r[3], r[2]) for i, r in enumerate(_posts)) + '</div>'
FF = '''<div class="fluentform ff-default fluentform_wrapper_1"><form class="frm-fluent-form fluent_form_1" action="#" onsubmit="return false"><fieldset style="border:0;padding:0;margin:0">
<div class="ff-t-container ff-column-container"><div class="ff-t-cell"><div class="ff-el-group"><div class="ff-el-input--label"><label>Name</label></div><div class="ff-el-input--content"><input class="ff-el-form-control" type="text"></div></div></div><div class="ff-t-cell"><div class="ff-el-group"><div class="ff-el-input--label"><label>Work email</label></div><div class="ff-el-input--content"><input class="ff-el-form-control" type="email"></div></div></div></div>
<div class="ff-el-group"><div class="ff-el-input--label"><label>Company</label></div><div class="ff-el-input--content"><input class="ff-el-form-control" type="text"></div></div>
<div class="ff-el-group"><div class="ff-el-input--label"><label>Country</label></div><div class="ff-el-input--content"><input class="ff-el-form-control" type="text"></div></div>
<div class="ff-el-group"><div class="ff-el-input--label"><label>What do you need?</label></div><div class="ff-el-input--content"><select class="ff-el-form-control"><option>Add engineers</option><option>Build software</option></select></div></div>
<div class="ff-el-group"><div class="ff-el-input--label"><label>Message</label></div><div class="ff-el-input--content"><textarea class="ff-el-form-control" rows="5"></textarea></div></div>
<div class="ff_submit_btn_wrapper"><button type="submit" class="ff-btn ff-btn-submit">Send message</button></div></fieldset></form></div>'''
route = {u: ('index.html' if u == '/' else u.strip('/').replace('/', '__') + '.html') for u in files}
for u, f in files.items():
    body = open(f).read()
    title = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    t = re.sub(r'<[^>]+>', '', title.group(1)).strip() if title else 'Virtej'
    doc = header + body + footer
    doc = re.sub(r'<!--.*?-->', '', doc, flags=re.S)
    doc = re.sub(r'\[virtej_posts[^\]]*\]', _cards, doc)
    doc = re.sub(r'\[fluentform[^\]]*\]', lambda m: FF, doc)
    doc = doc.replace('src="/wp-content/themes/virtej/assets/img/', 'src="assets/img/')
    doc = doc.replace('action="/wp-admin/admin-post.php"', 'action="#"')
    doc = re.sub(r'href="(/[^"#]*)(#[^"]*)?"', lambda m: 'href="%s%s"' % (route.get(m.group(1), '#'), m.group(2) or '') if m.group(1) in route else 'href="#"', doc)
    out = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | Virtej preview</title><meta name="claude:search" content="A multi-page website preview for Virtej Technologies, a software staffing and development company. Pages include a home page with a team builder, services, case studies, FAQ and contact. Light design with cobalt and lime accents, photography and scroll animations."><link rel="icon" href="assets/img/virtej-mark.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/css/preview.css?v=%s"></head><body>%s<script src="assets/js/preview.js?v=%s"></script></body></html>' % (t, VER, doc, VER)
    if u == '/': out = out.replace('<body>', '<body><script>window.VT_SPLASH_ALWAYS=1</script>', 1)
    open(os.path.join(OUT, route[u]), 'w').write(out)
print(len(files), 'pages ->', OUT)
