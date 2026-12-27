"""Pages that are not written out in the content document: the Resources hub, privacy policy, terms, cookie policy and thank-you page.
They follow the same layout. Legal text is a plain-English DRAFT and is marked for a lawyer's read before publishing."""
from render import *

def _sec(title, body_html, n):
    sid = slug(title)
    return '<section class="sec doc-sec%s" id="%s" aria-labelledby="%s-h"><div class="wrap doc-grid"><div class="doc-head"><h2 id="%s-h" class="big">%s</h2></div><div class="doc-body">%s</div></div></section>' % (' alt' if n % 2 == 0 else '', sid, sid, sid, esc(title), body_html)

def _hero(url, name, h1, lede, site, extra=''):
    cr, bc = crumbs(url, name, site)
    return '<section class="hero page-hero doc-hero" aria-labelledby="ph-h"><div class="wrap hero-inner">%s<h1 id="ph-h">%s</h1><p class="updated">Last updated: %s</p>%s%s</div></section>' % (cr, esc(h1), UPDATED, ('<p class="lead">%s</p>' % lede) if lede else '', extra), bc

def _p(t, site, url): return '<p>%s</p>' % inline(t, site, url)
def _ul(items, site, url): return '<ul class="checks">%s</ul>' % ''.join('<li>%s</li>' % inline(i, site, url) for i in items)

def build(url, site):
    if url == '/resources/':
        hero, bc = _hero(url, 'Resources', 'Resources: guides on hiring, outsourcing and monitoring',
                         'Plain answers for people deciding how to add engineers, outsource a build or monitor a site. Read the guides, or <a href="/faq/">start with the FAQ</a>.', site)
        body = '<section class="sec" aria-label="Guides"><div class="wrap">[virtej_posts count="12"]</div></section>'
        closing = '<section class="closing" aria-labelledby="c-h"><div class="marquee" aria-hidden="true"><div>%s</div></div><div class="wrap closing-in"><div><h2 id="c-h">Have a question we have not answered?</h2><p>Ask us. We reply with a plan and a price you can review before you commit.</p></div><a class="big-btn" href="/contact/">Book a call</a></div></section>' % ''.join("<span>Ask us</span>" for _ in range(4))
        return wrap_main(hero + body + closing, [bc, {'@type': 'CollectionPage', 'name': 'Resources', 'url': SITE + url, 'isPartOf': {'@id': SITE + '/#website'}, 'publisher': {'@id': SITE + '/#organization'}}], 'doc')
    if url == '/thank-you/':
        hero, bc = _hero(url, 'Thank you', 'Thank you. We have your message.', 'We read every message, then reply with questions or a proposed plan. You see the scope and price before anything starts.', site,
                         '<div class="actions"><a class="btn-dark" href="/">Back to the homepage</a><a class="btn-out" href="/services/">See our services</a></div>')
        return wrap_main(hero, [bc], 'doc')
    if url == '/privacy-policy/':
        hero, bc = _hero(url, 'Privacy Policy', 'Privacy policy',
                         '<span class="todo">Legal: draft for a lawyer to review before publishing, especially for US, Malaysian and Pakistani data rules</span>', site)
        S = [
         ('Who we are', _p('This website is run by Virtej Technologies, registered in Karachi, Pakistan, with an office in Kuala Lumpur, Malaysia. Clients in the United States and Canada contract with Virtechion Inc., Humble, Texas. In this policy, "we" means the company you deal with.', site, url)),
         ('What we collect', _ul(['What you send us through the contact form: name, work email, company, country, the kind of help you need, and your message.', 'Technical data your browser shares when you visit: IP address, device and browser type, and the pages you view.', 'Cookies and similar tools. See the [cookie policy].'], site, url)),
         ('How we use it', _ul(['To reply to your message and send you a proposal.', 'To run, secure and improve this website.', 'To meet legal and accounting duties.'], site, url) + _p('We do not sell your data.', site, url)),
         ('Who we share it with', _p('We share data only with the services that help us run the site and reply to you, such as web hosting, email and analytics. [Legal: list the providers you actually use.] We may also share data when the law requires it.', site, url)),
         ('Where it is stored', _p('Our team works from Pakistan and Malaysia, and our US company is in Texas, so your data may be handled in those countries. [Legal: add the safeguards you use for transfers.]', site, url)),
         ('How long we keep it', _p('We keep enquiries only as long as we need them to deal with your request and to keep sensible business records. [Legal: set the retention period.]', site, url)),
         ('Your rights', _p('Depending on where you live, you may have the right to see, correct or delete the data we hold about you, to object to how we use it, and to complain to a data protection authority. To use these rights, contact us. [Legal: confirm the rights and the legal basis for each country you serve.]', site, url)),
         ('Contact us', _p('Write to us through the [contact page]. [Public email: add the privacy contact address.]', site, url)),
         ('Changes to this policy', _p('If we change this policy, we post the new version here and update the date at the top.', site, url)),
        ]
    elif url == '/terms/':
        hero, bc = _hero(url, 'Terms', 'Website terms of use',
                         '<span class="todo">Legal: draft for a lawyer to review before publishing</span>', site)
        S = [
         ('About these terms', _p('These terms cover your use of this website. Work we do for clients is governed by a separate written agreement signed before work starts. US and Canadian clients sign with Virtechion Inc.; clients elsewhere sign with Virtej Technologies.', site, url)),
         ('Using the website', _ul(['Use the site lawfully and do not try to disrupt it or gain access to parts you are not meant to see.', 'Do not copy or republish our content without our written permission.', 'Information on this site is general. It is not an offer or a quote. We confirm scope and price in writing.'], site, url)),
         ('Our content and brand', _p('The text, design and logos on this site belong to us or our licensors. You may link to our pages and quote short passages with credit.', site, url)),
         ('No warranty', _p('We work to keep the site accurate and available, but we provide it as is and cannot promise it will be free of errors or interruptions.', site, url)),
         ('Limits on our liability', _p('To the extent the law allows, we are not liable for loss that comes from using this website. Nothing here limits liability that the law does not allow us to limit. [Legal: confirm wording.]', site, url)),
         ('Links to other sites', _p('We may link to other websites. We do not control them and are not responsible for their content.', site, url)),
         ('Governing law', _p('[Legal: state the governing law and courts for website use.]', site, url)),
         ('Contact', _p('Questions about these terms: use the [contact page].', site, url)),
        ]
    elif url == '/cookie-policy/':
        hero, bc = _hero(url, 'Cookie Policy', 'Cookie policy',
                         '<span class="todo">Legal: draft. Update the table to match the cookies your plugins really set</span>', site)
        S = [
         ('What cookies are', _p('Cookies are small files a website stores in your browser. Some are needed for the site to work. Others help us understand how the site is used.', site, url)),
         ('The cookies we use', '<div class="tbl-wrap" tabindex="0"><table class="tbl"><thead><tr><th scope="col">Type</th><th scope="col">Purpose</th><th scope="col">Needs your consent</th></tr></thead><tbody>'
            '<tr><th scope="row">Strictly necessary</th><td>Keep the site secure and working, and remember your cookie choice.</td><td>No</td></tr>'
            '<tr><th scope="row">Analytics</th><td>Count visits and show which pages are read. ' + inline('[Legal: name the tool you use.]', site, url) + '</td><td>Yes, where the law requires it</td></tr>'
            '<tr><th scope="row">Marketing</th><td>We do not use marketing cookies. ' + inline('[Legal: confirm.]', site, url) + '</td><td>Not applicable</td></tr></tbody></table></div>'),
         ('How to control cookies', _p('You can accept or refuse non-essential cookies in the cookie banner, and you can delete cookies or block them in your browser settings. Blocking some cookies may affect how the site works.', site, url)),
         ('More information', _p('See our [privacy policy] for how we handle personal data, or use the [contact page] to ask us a question.', site, url)),
        ]
    else:
        return None
    body = ''.join(_sec(t, b, i + 1) for i, (t, b) in enumerate(S))
    return wrap_main(hero + body, [bc, {'@type': 'WebPage', 'name': url.strip('/').replace('-', ' ').title(), 'url': SITE + url, 'isPartOf': {'@id': SITE + '/#website'}, 'publisher': {'@id': SITE + '/#organization'}}], 'doc')

META = {
 '/resources/': dict(name='Resources', h1='Resources: guides on hiring, outsourcing and monitoring', title='Resources: Guides on Staff Augmentation | Virtej', desc='Plain guides on staff augmentation, outsourcing, white-label partners and workplace monitoring, from the Virtej team.', kw='staff augmentation guides', schema='off'),
 '/privacy-policy/': dict(name='Privacy Policy', h1='Privacy policy', title='Privacy Policy | Virtej Technologies', desc='How Virtej Technologies collects, uses and protects the personal data you share through this website.', kw='', schema='off'),
 '/terms/': dict(name='Terms', h1='Website terms of use', title='Website Terms of Use | Virtej Technologies', desc='The terms for using the Virtej Technologies website. Client work is covered by a separate written agreement.', kw='', schema='off'),
 '/cookie-policy/': dict(name='Cookie Policy', h1='Cookie policy', title='Cookie Policy | Virtej Technologies', desc='Which cookies the Virtej Technologies website uses, what they do and how to control them.', kw='', schema='off'),
 '/thank-you/': dict(name='Thank you', h1='Thank you. We have your message.', title='Thank You | Virtej Technologies', desc='Thank you for contacting Virtej Technologies. We will reply with questions or a proposed plan.', kw='', schema='off', robots='noindex'),
}
