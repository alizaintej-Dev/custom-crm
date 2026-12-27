"""Reads Virtej_website_content.docx and returns pages as structured data.
Used by build_batch.py. Keeps every fact in the owner's document; nothing is invented here."""
import re, zipfile, html

def paragraphs(path):
    x = zipfile.ZipFile(path).read('word/document.xml').decode()
    out = []
    def ptext(p): return html.unescape(''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', p))).strip()
    for blk in re.findall(r'<w:tbl>.*?</w:tbl>|<w:p[ >].*?</w:p>', x, flags=re.S):
        if blk.startswith('<w:tbl>'):
            rows = []
            for tr in re.findall(r'<w:tr[ >].*?</w:tr>', blk, flags=re.S):
                cells = [' '.join(ptext(p) for p in re.findall(r'<w:p[ >].*?</w:p>', tc, flags=re.S)).strip() for tc in re.findall(r'<w:tc>.*?</w:tc>', tr, flags=re.S)]
                rows.append(cells)
            out.append(('Table', '\x1e'.join('\x1f'.join(r) for r in rows)))
            continue
        st = re.search(r'<w:pStyle w:val="([^"]+)"', blk)
        t = ptext(blk)
        if t:
            out.append((st.group(1) if st else 'Normal', t))
    return out

def sections(paras):
    """Split into pages: a Heading2 that starts with PAGE:, CASE STUDY, POST starts a page."""
    pages, cur = [], None
    for st, t in paras:
        if st == 'Heading1':
            cur = None
            continue
        if st == 'Heading2' and re.match(r'(PAGE:|CASE STUDY \d|POST \d)', t):
            cur = {'kind': t.split(':')[0].split(' ')[0].lower(), 'name': t.split(':', 1)[1].strip() if ':' in t else t, 'blocks': []}
            pages.append(cur)
            continue
        if st == 'Heading2' and cur is not None and not t.startswith('H1:'):
            cur = None  # e.g. 'OUTLINES FOR POSTS 4 TO 9' ends the previous post
            continue
        if cur is not None:
            cur['blocks'].append((st, t))
    return pages

META = re.compile(r'URL:\s*(?P<url>\S+)\s+Title tag:\s*(?P<title>.*?)\s+Meta description:\s*(?P<desc>.*?)(?:\s+Primary keyword:\s*(?P<kw>.*?)(?:\s*·\s*(?:Supporting|Secondary):\s*(?P<sup>.*?))?(?:\s+Author:\s*(?P<author>.*?)\s*·\s*Published:\s*(?P<pub>.*?)\s*·\s*Last updated:\s*(?P<lu>.*))?)?$', re.S)

def read_page(pg):
    b = pg['blocks']
    meta, h1, rest = None, None, []
    for i, (st, t) in enumerate(b):
        if meta is None and t.startswith('URL:'):
            raw = t
            body_after = None
            if '## H1:' in raw:  # case studies keep everything in one paragraph
                raw, body_after = raw.split('## H1:', 1)
            m = META.search(raw.strip())
            meta = m.groupdict() if m else None
            if body_after is not None:
                pg['cs_raw'] = body_after.strip()
                if pg['kind'] == 'page': h1 = pg['cs_raw']
            continue
        if h1 is None and st == 'Heading2' and t.startswith('H1:'):
            h1 = t[3:].strip()
            continue
        rest.append((st, t))
    pg['meta'], pg['h1'], pg['rest'] = meta, h1, rest
    return pg

def load(path):
    return [read_page(p) for p in sections(paragraphs(path))]

if __name__ == '__main__':
    import sys
    for p in load(sys.argv[1]):
        m = p['meta'] or {}
        t, d = m.get('title', ''), m.get('desc', '')
        flag = ('TITLE>60 ' if len(t) > 60 else '') + ('DESC>160 ' if len(d) > 160 else '') + ('' if m else 'NO-META ')
        print(f"{p['kind']:5} {m.get('url','?'):62} t{len(t):3} d{len(d):3} {flag}| {p['name']}")
