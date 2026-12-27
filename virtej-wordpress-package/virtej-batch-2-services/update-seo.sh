#!/usr/bin/env bash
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
