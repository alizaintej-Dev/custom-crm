#!/usr/bin/env bash
# Batch 1 (core) for virtejtechnologies.com. Creates (or updates) each page with its content and the Rank Math title, description,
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
upsert home Home content/home.html 'Software Development and Dedicated Engineers | Virtej' 'Virtej builds custom software and supplies dedicated engineers from Pakistan and Malaysia to agencies, tech teams and enterprises worldwide.' brand-led off ''
upsert about About content/about.html 'About Virtej Technologies | Karachi, Kuala Lumpur, Texas' 'Virtej Technologies is a software and engineering team registered in Karachi, with offices in Kuala Lumpur and a US entity in Humble, Texas.' 'brand / entity page' off ''
upsert contact Contact content/contact.html 'Contact Virtej Technologies | Book a Call or Send a Brief' 'Tell us the role you need to fill or the software you need built. We reply with a plan and price. Offices in Karachi, Kuala Lumpur and Texas.' 'brand / contact' off ''
upsert services 'Services hub' content/services.html 'IT Services: Engineers, Software and Monitoring | Virtej' 'Staff augmentation, dedicated developers, offshore development, custom software, white-label work, and workplace monitoring from Virtej.' 'it services' off ''
upsert faq FAQ content/faq.html 'Virtej FAQ: Engineers, Pricing, Contracts and Delivery' 'Answers about how Virtej supplies engineers, how pricing works, who signs the contract, where work is delivered and how we protect your IP.' 'brand FAQ' off ''
upsert case-studies 'Case Studies hub' content/case-studies.html 'Case Studies: Software, Staffing and Placement | Virtej' 'Six anonymised project snapshots from Virtej: fintech staff augmentation, relocated developers, inventory software, and more. Client names removed.' 'case studies' off ''
upsert case-studies/fintech-engineering-team 'Eight developers embedded with a Malaysian fintech' content/case-studies__fintech-engineering-team.html 'Fintech Staff Augmentation Case Study | Virtej Technologies' 'How Virtej added eight developers to a Malaysian fintech through monthly engineering seats. No recruiter fees and no local hiring search.' '' off ''
upsert case-studies/oracle-developers-relocation 'Oracle PL/SQL developers relocated to Malaysia' content/case-studies__oracle-developers-relocation.html 'Tech Placement Case Study: Oracle PL/SQL Developers' 'Virtej placed and relocated three Oracle PL/SQL developers to Malaysia for a global IT consultancy: two from Pakistan, one from Bangladesh.' '' off ''
upsert case-studies/inventory-portal 'An inventory portal that replaced Google Sheets' content/case-studies__inventory-portal.html 'Inventory Management Software Case Study | Virtej' 'A custom web portal from Virtej moved one company’s stock tracking off Google Sheets and into software built around its own process.' '' off ''
upsert case-studies/agent-banking-mobile 'Moving agent banking from POS to mobile' content/case-studies__agent-banking-mobile.html 'Agent Banking Mobile Consultancy Case Study | Virtej' 'Virtej gave technical consultancy to a government bank in Malaysia that was moving agent banking from point-of-sale devices to mobile.' '' off ''
upsert case-studies/food-and-beverage-software 'Software for a food and beverage group' content/case-studies__food-and-beverage-software.html 'Food and Beverage Software Case Study | Virtej Technologies' 'Virtej built custom software for a group of food and beverage companies. Read the problem, what we built and how the project ran.' '' off ''
upsert case-studies/white-label-shopify-build 'A Shopify build for a Canadian agency client' content/case-studies__white-label-shopify-build.html 'White-Label Shopify Build Case Study | Virtej Technologies' 'How Virtej built a Shopify store as a white-label production partner for a Canadian agency client, at a fixed price agreed before work began.' '' off ''
# front page
wp option update show_on_front page
wp option update page_on_front "$(cat /tmp/virtej-id-home)"
wp rewrite structure "/%postname%/" --hard
wp theme activate virtej

echo "Done. Next: set the permalink structure, check Rank Math, upload the images, and replace the yellow placeholder notes."
