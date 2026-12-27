# Virtej Technologies: WordPress package

Everything for virtejtechnologies.com, built the same way as the Virtechion package: a block theme, page content files, Rank Math SEO fields, schema, redirects and robots.

## What is in the folder

| File or folder | What it is |
|---|---|
| `virtej-theme.zip` | The theme. Upload under Appearance, Themes, Add New. |
| `virtej-batch-1-core.zip` | Home, About, Contact, Services hub, FAQ, Case studies hub and 6 case studies (12 pages) |
| `virtej-batch-2-services.zip` | 12 service and programme pages and the 4 workplace-monitoring sub-pages (16 pages) |
| `virtej-batch-3-locations.zip` | Locations hub, 9 English country pages, and the German, Dutch and Spanish pages (14 pages) |
| `virtej-batch-4-resources-legal.zip` | Resources hub, 3 blog posts, privacy policy, terms, cookie policy, thank-you page (8 pages) |
| `pages-inventory.csv` | Every page: URL, title tag, meta description, H1, focus keyword, schema, batch |
| `placeholders.csv` | Every open item (yellow notes on the pages) that you need to answer |
| `redirects.csv`, `redirects-rank-math.txt` | 301 redirects and how to import them |
| `robots.txt.sample`, `llms.txt` | Crawler rules (including AI search crawlers) and a summary file for AI assistants |
| `media-needed.txt` | Photos and files to replace or add |
| `fluent-forms-contact-form.md` | Fields and settings for the Fluent Forms contact form |
| `source/`, `tools/` | The content document and the scripts that built the pages, so later edits can be regenerated |

## Install order

1. **Theme.** Upload and activate `virtej-theme.zip`.
2. **Plugins.** Install Rank Math SEO and Fluent Forms (as on Virtechion). For email, install an SMTP plugin (WordPress's own mail often lands in spam). Then build the contact form: the field list and settings are in `fluent-forms-contact-form.md`. The Contact page already holds the `[fluentform id="1"]` shortcode; change the ID if yours differs.
3. **Import the pages, batch by batch.** Upload a batch zip, unzip it, open an SSH terminal in the WordPress folder and run:
   ```
   STATUS=draft bash virtej-batch-1-core/import/import-pages.sh
   ```
   Look at the pages, then run it again with `STATUS=publish`. Repeat for batches 2, 3 and 4. The script is safe to re-run: it updates pages that exist and creates the ones that do not. Batch 1 also sets the front page and activates the theme. Batch 4 sets post links to `/resources/post-name/`.
4. **SEO.** Rank Math already has each page's title, description, focus keyword and schema type from the import. `update-seo.sh` in each batch re-applies the keywords and schema types if you ever need to.
5. **Redirects.** Rank Math, Redirections, Import: `redirects.csv`.
6. **robots.txt and llms.txt.** Copy the text of `robots.txt.sample` into Rank Math, General Settings, Edit robots.txt. Upload `llms.txt` to the site root.
7. **Placeholders.** Work through `placeholders.csv`. On each page, yellow notes mark the open items. Delete a note or replace it with the real text.
8. **Photos.** The photos are free stock images from Pexels. Replace them with real team and office photos: same file names, in `wp-content/themes/virtej/assets/img/photos/`.

## SEO and schema, as built

- One H1 per page, a breadcrumb, a "last updated" line and an on-page navigation bar on every content page.
- Schema as JSON-LD on every page: breadcrumbs everywhere, FAQPage where the page has questions, AboutPage, ContactPage, CollectionPage and ItemList on the hubs, WebPage on case studies and locations. Rank Math adds the Service schema on service pages and Article on posts.
- Organization (with the three offices) and WebSite schema print once on the home page, from the theme. The theme asks Rank Math to leave out its own copies on the front page.
- No review, rating or award markup, on purpose. Add it only when real, collected reviews exist.
- German, Dutch and Spanish pages carry their own language tag. Ask a native speaker to read them before launch.
- Posts go to `/resources/`; the Resources page lists them automatically.

## Not tested here

The import scripts were checked for syntax and run against a stand-in for WP-CLI, not on a real WordPress site. Run batch 1 on staging first. The Rank Math settings (schema, redirects) need a look in the dashboard after the first import.

## Written by us, not in the content document

The Resources hub text, the privacy policy, terms, cookie policy and thank-you page are drafts. The legal pages must be read by a lawyer before launch. Their title tags and descriptions are also ours.
