#!/usr/bin/env bash
# Batch 4 (resources-legal) for virtejtechnologies.com. Creates (or updates) each page with its content and the Rank Math title, description,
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
upsert resources Resources content/resources.html 'Resources: Guides on Staff Augmentation | Virtej' 'Plain guides on staff augmentation, outsourcing, white-label partners and workplace monitoring, from the Virtej team.' 'staff augmentation guides' off ''
upsert_post what-is-staff-augmentation 'What is staff augmentation, and how is it different from outsourcing?' content/resources__what-is-staff-augmentation.html 'What Is Staff Augmentation? How It Differs From Outsourcing' 'Staff augmentation adds outside engineers to your own team. Learn how it works, how it differs from outsourcing, and when to choose each.' 'what is staff augmentation' article 'Staff augmentation'
upsert_post how-to-run-a-workplace-monitoring-pilot 'How to run a workplace monitoring pilot at one site' content/resources__how-to-run-a-workplace-monitoring-pilot.html 'How to Run a Workplace Monitoring Pilot at One Site' 'A step-by-step guide to piloting workplace monitoring at one site: pick the problem, map procedures, set privacy rules, and judge the results.' 'how to start workplace monitoring' article 'Workplace monitoring'
upsert_post how-to-choose-a-white-label-development-partner 'How to choose a white-label development partner' content/resources__how-to-choose-a-white-label-development-partner.html 'How to Choose a White-Label Development Partner' 'A practical checklist for agencies choosing a white-label web development partner: pricing terms, confidentiality, quality control and exit.' 'white label development partner' article White-label
upsert privacy-policy 'Privacy Policy' content/privacy-policy.html 'Privacy Policy | Virtej Technologies' 'How Virtej Technologies collects, uses and protects the personal data you share through this website.' '' off ''
upsert terms Terms content/terms.html 'Website Terms of Use | Virtej Technologies' 'The terms for using the Virtej Technologies website. Client work is covered by a separate written agreement.' '' off ''
upsert cookie-policy 'Cookie Policy' content/cookie-policy.html 'Cookie Policy | Virtej Technologies' 'Which cookies the Virtej Technologies website uses, what they do and how to control them.' '' off ''
upsert thank-you 'Thank you' content/thank-you.html 'Thank You | Virtej Technologies' 'Thank you for contacting Virtej Technologies. We will reply with questions or a proposed plan.' '' off noindex

# posts live under /resources/ and the Resources page is a normal page that lists them
wp rewrite structure "/resources/%postname%/" --hard
echo "Done. Next: set the permalink structure, check Rank Math, upload the images, and replace the yellow placeholder notes."
