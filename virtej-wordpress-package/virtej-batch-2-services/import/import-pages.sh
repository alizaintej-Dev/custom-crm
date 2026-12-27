#!/usr/bin/env bash
# Batch 2 (services) for virtejtechnologies.com. Creates (or updates) each page with its content and the Rank Math title, description,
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
upsert staff-augmentation 'IT Staff Augmentation' content/staff-augmentation.html 'IT Staff Augmentation Services | Virtej Technologies' 'Add a full-time engineer to your team for a monthly seat price. No placement fee. IT staff augmentation from Pakistan and Malaysia.' 'it staff augmentation' service ''
upsert hire-dedicated-developers 'Hire Dedicated Developers' content/hire-dedicated-developers.html 'Hire Dedicated Developers | Virtej Technologies Teams' 'Hire dedicated developers who work only on your product. Screened engineers from Pakistan and Malaysia, monthly pricing, no placement fee.' 'hire dedicated developers' service ''
upsert offshore-development 'Offshore Development' content/offshore-development.html 'Offshore Software Development Team | Virtej Technologies' 'An offshore development team in Pakistan and Malaysia that builds and delivers your product. Fixed price or monthly seats, no placement fee.' 'offshore development' service ''
upsert white-label-development 'White-Label Development' content/white-label-development.html 'White-Label Web Development for Agencies | Virtej' 'White-label web design and development for agencies. We build under your brand at a fixed price, with no retainer and no minimum. Book a call.' 'white label web development' service ''
upsert custom-software-development 'Custom Software Development' content/custom-software-development.html 'Custom Software Development Company | Virtej Technologies' 'Custom software built around how your business runs. Fixed-price scopes, delivered in phases by engineers in Pakistan and Malaysia.' 'custom software development' service ''
upsert web-and-mobile-app-development 'Web and Mobile App Development' content/web-and-mobile-app-development.html 'Web and Mobile App Development Company | Virtej' 'Web apps, websites and mobile apps built by Virtej engineers in Pakistan and Malaysia. Fixed price, phased delivery, code you own.' 'mobile app development company' service ''
upsert tech-placement 'Tech Placement and Recruitment' content/tech-placement.html 'Tech Placement and Recruitment | Virtej Technologies' 'Pre-screened engineers placed with employers in Malaysia and Asia-Pacific, with relocation handled. In-house recruiters and partner agencies.' 'tech placement' service ''
upsert inventory-management-system 'Inventory Management System' content/inventory-management-system.html 'Inventory Management System for Multi-Outlet Businesses' 'Replace stock spreadsheets with one inventory system for outlets, warehouses and kitchens. Built by Virtej for businesses in Asia and the Gulf.' 'inventory management system' service ''
upsert complaint-management-system 'Complaint Management System' content/complaint-management-system.html 'Complaint Management System for Banks and Utilities' 'Track every complaint from first contact to resolution, with service-level alerts and dashboards. Built by Virtej for service-heavy organisations.' 'complaint management system' service ''
upsert workplace-monitoring 'Workplace Monitoring' content/workplace-monitoring.html 'Workplace Monitoring Services: Manual and AI | Virtej' 'Workplace monitoring for plants, warehouses and branch networks. Manual monitoring, AI-assisted monitoring, or both, started at one site.' 'workplace monitoring' service ''
upsert workplace-monitoring/ai-assisted-monitoring 'AI-Assisted Monitoring' content/workplace-monitoring__ai-assisted-monitoring.html 'AI Video Monitoring and Video Analytics | Virtej' 'AI-assisted monitoring watches every camera feed and flags events for review, adding coverage and speed to your existing monitoring.' 'video analytics' service ''
upsert workplace-monitoring/manual-monitoring 'Manual Monitoring' content/workplace-monitoring__manual-monitoring.html 'Manual Workplace Monitoring Service | Virtej Technologies' 'Trained monitors watch your sites live and on record, with clear reporting. Manual monitoring brings human judgment to every incident.' 'cctv monitoring service' service ''
upsert workplace-monitoring/ai-vs-manual-monitoring 'AI vs Manual Monitoring' content/workplace-monitoring__ai-vs-manual-monitoring.html 'AI vs Manual Surveillance: Which Fits Your Site?' 'Compare manual and AI-assisted workplace monitoring on judgment, coverage, speed, scale and privacy, and see when to combine them.' 'ai vs manual surveillance' service ''
upsert workplace-monitoring/privacy-and-compliance 'Privacy and Compliance' content/workplace-monitoring__privacy-and-compliance.html 'Workplace Monitoring Privacy and Compliance | Virtej' 'What our monitoring watches, how notice and consent work, how long records are kept, and why Virtej does not offer covert monitoring of staff.' 'workplace monitoring privacy' service ''
upsert startup-clinic 'Startup Clinic' content/startup-clinic.html 'Startup Clinic: Product Build and Investor Introductions' 'Startup Clinic helps early-stage founders with product development, go-to-market planning and investor introductions. Start with a paid sprint.' none service ''
upsert outsourcing-ninja 'Outsourcing Ninja' content/outsourcing-ninja.html 'Outsourcing Ninja: BPO and Back-Office Outsourcing' 'Outsourcing Ninja is Virtej’s business process outsourcing service for back-office and operational work. Start with one process and a clear pilot.' none service ''


echo "Done. Next: set the permalink structure, check Rank Math, upload the images, and replace the yellow placeholder notes."
