#!/bin/sh
# Runs inside a clean container: the single file must start, and `codo ui` must answer on the printed address.
set -e
export CODO_LANG=en HOME=/tmp/home; mkdir -p "$HOME" /tmp/project
/codo version
/codo ui /tmp/project --no-browser > /tmp/ui.log 2>&1 &
url=""
for i in $(seq 1 60); do
  url="$(grep -oE 'http://(127\.0\.0\.1|localhost):[0-9]+/[^ ]*' /tmp/ui.log | head -1 || true)"
  [ -n "$url" ] && break; sleep 1
done
[ -n "$url" ] || { echo "no address printed"; cat /tmp/ui.log; exit 1; }
code="$(curl -s -o /tmp/page.html -w '%{http_code}' "$url")"
echo "codo ui: HTTP $code, $(wc -c < /tmp/page.html) bytes"
[ "$code" = 200 ] || { cat /tmp/ui.log; exit 1; }
