#!/usr/bin/env bash
# Batch 3 (locations) for virtejtechnologies.com. Creates (or updates) each page with its content and the Rank Math title, description,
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
upsert locations 'Locations hub' content/locations.html 'Where Virtej Works: US, UK, Asia, Gulf and More' 'Virtej serves clients in the US, Canada, UK, Malaysia, Singapore, UAE, Pakistan, Australia, New Zealand, Germany, the Netherlands and Spain.' '' off ''
upsert locations 'Locations hub' content/locations.html 'Where Virtej Works: US, UK, Asia, Gulf and More' 'Virtej serves clients in the US, Canada, UK, Malaysia, Singapore, UAE, Pakistan, Australia, New Zealand, Germany, the Netherlands and Spain.' '' off ''
upsert locations/usa 'United States' content/locations__usa.html 'Staff Augmentation and Dev Teams for US Companies' 'Add engineers to your US team with monthly seats, or use Virtej as your white-label production partner. Contracts through Virtechion Inc., Texas.' 'staff augmentation' off ''
upsert locations/canada Canada content/locations__canada.html 'Staff Augmentation and White-Label for Canadian Teams' 'Engineers on monthly seats and white-label web development for Canadian agencies. Contracts through Virtechion Inc., invoiced in Canadian dollars.' 'staff augmentation canada' off ''
upsert locations/united-kingdom 'United Kingdom' content/locations__united-kingdom.html 'Staff Augmentation and Dev Teams for UK Companies' 'UK teams add engineers on monthly seats, and UK agencies use Virtej for white-label web work. Strong working-hours overlap from Karachi.' 'staff augmentation uk' off ''
upsert locations/malaysia Malaysia content/locations__malaysia.html 'Custom Software and Tech Placement in Malaysia | Virtej' 'Virtej in Kuala Lumpur: custom software, engineers on monthly seats, tech placement with relocation, and AI-assisted workplace monitoring.' 'custom software development malaysia' off ''
upsert locations/singapore Singapore content/locations__singapore.html 'Custom Software and IT Outsourcing for Singapore' 'Custom software, IT outsourcing and AI-assisted video monitoring for Singapore businesses, delivered from Kuala Lumpur and Karachi.' 'custom software development singapore' off ''
upsert locations/uae UAE content/locations__uae.html 'App and Software Development for UAE Businesses' 'Mobile apps, custom software and inventory systems for businesses in Dubai and the UAE, built by Virtej engineers in Pakistan and Malaysia.' 'mobile app development company dubai' off ''
upsert locations/pakistan Pakistan content/locations__pakistan.html 'Software House in Karachi | Virtej Technologies Pakistan' 'Virtej is a Karachi software house building custom software, complaint and inventory systems, and workplace monitoring for Pakistani organisations.' 'software house' off ''
upsert locations/australia Australia content/locations__australia.html 'Custom Software and White-Label for Australia | Virtej' 'Custom software, engineers on monthly seats and white-label web development for Australian businesses and agencies, from Kuala Lumpur and Karachi.' 'custom software development australia' off ''
upsert locations/new-zealand 'New Zealand' content/locations__new-zealand.html 'Software Development Agency for New Zealand | Virtej' 'Custom software, engineers on monthly seats and white-label web work for New Zealand companies and agencies, delivered from Malaysia and Pakistan.' 'software development agency' off ''
upsert de/softwareentwicklung-agentur Germany content/de__softwareentwicklung-agentur.html 'Softwareentwicklung Agentur und Entwickler mieten | Virtej' 'Virtej entwickelt individuelle Software und stellt Entwickler aus Pakistan und Malaysia. Festpreis oder Monatspreis, ohne Vermittlungsgebühr.' 'softwareentwicklung agentur' off ''
upsert nl/it-detachering Netherlands content/nl__it-detachering.html 'IT-detachering en maatwerk software | Virtej Technologies' 'Virtej detacheert ontwikkelaars uit Pakistan en Maleisië en bouwt maatwerk software. Maandprijs per ontwikkelaar, geen bemiddelingskosten.' 'it detachering' off ''
upsert es/desarrollo-de-software-a-medida Spain content/es__desarrollo-de-software-a-medida.html 'Desarrollo de software a medida y equipos | Virtej' 'Virtej desarrolla software a medida y aporta desarrolladores desde Pakistán y Malasia. Precio fijo o mensual, sin comisión de intermediación.' 'desarrollo de software a medida' off ''


echo "Done. Next: set the permalink structure, check Rank Math, upload the images, and replace the yellow placeholder notes."
