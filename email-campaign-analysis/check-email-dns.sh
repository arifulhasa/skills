#!/usr/bin/env bash
# Verify the sending-domain DNS for mail.rankfirstlab.com
# Run AFTER adding records, and again after clicking "Start authentication".
#
#   bash check-email-dns.sh
#
# Needs only `dig`. Nothing is changed; this only reads public DNS.

DOMAIN="rankfirstlab.com"
SUB="mail.${DOMAIN}"
DKIM_SEL="google._domainkey.${SUB}"

PASS=0; FAIL=0
ok()   { printf '  \033[32mPASS\033[0m  %s\n' "$1"; PASS=$((PASS+1)); }
bad()  { printf '  \033[31mFAIL\033[0m  %s\n' "$1"; FAIL=$((FAIL+1)); }
warn() { printf '  \033[33mWARN\033[0m  %s\n' "$1"; }

section() { printf '\n\033[1m%s\033[0m\n' "$1"; }

if ! command -v dig >/dev/null 2>&1; then
  echo "dig not found. Install bind-utils (dnf) or dnsutils (apt)." >&2
  exit 2
fi

section "1. MX — does the subdomain route mail at all?"
MX=$(dig +short MX "$SUB" | head -1)
if echo "$MX" | grep -qi "smtp.google.com"; then
  ok "MX -> $MX"
elif [ -z "$MX" ]; then
  bad "No MX on $SUB. Mail to you@$SUB will bounce."
  echo "        Add: MX  $SUB  smtp.google.com  priority 1"
else
  bad "MX is '$MX' — expected smtp.google.com"
fi

section "2. SPF — exactly one record"
SPF_ALL=$(dig +short TXT "$SUB" | grep -i "v=spf1")
SPF_COUNT=$(printf '%s' "$SPF_ALL" | grep -c "v=spf1" || true)
if [ "$SPF_COUNT" -eq 1 ]; then
  if echo "$SPF_ALL" | grep -q "include:_spf.google.com"; then
    ok "One SPF record, includes Google: $SPF_ALL"
  else
    bad "SPF exists but missing include:_spf.google.com -> $SPF_ALL"
  fi
elif [ "$SPF_COUNT" -eq 0 ]; then
  bad "No SPF record on $SUB"
  echo "        Add: TXT  $SUB  \"v=spf1 include:_spf.google.com ~all\""
else
  bad "$SPF_COUNT SPF records found — this is a permanent SPF failure. Merge into one."
fi

section "3. DKIM — published AND signing"
DKIM=$(dig +short TXT "$DKIM_SEL")
if [ -z "$DKIM" ]; then
  bad "No DKIM TXT at $DKIM_SEL"
  echo "        Generate in Workspace admin -> Gmail -> Authenticate email (2048-bit)"
else
  ok "DKIM record published at $DKIM_SEL"
  if echo "$DKIM" | grep -qi "p=MII"; then
    ok "DKIM key looks 2048-bit (p=MII...)"
  else
    warn "DKIM key may be 1024-bit. 2048 is strongly preferred."
  fi
  echo "        NOTE: publishing the record is not enough."
  echo "        You must click 'Start authentication' in the admin console,"
  echo "        then confirm with a real send (see step 5)."
fi

section "4. DMARC — one of these must be present"
DM_SUB=$(dig +short TXT "_dmarc.$SUB")
DM_ROOT=$(dig +short TXT "_dmarc.$DOMAIN")
if [ -n "$DM_SUB" ]; then
  ok "DMARC on $SUB: $DM_SUB"
elif [ -n "$DM_ROOT" ]; then
  ok "DMARC inherited from root $DOMAIN: $DM_ROOT"
  echo "        Subdomain policy is governed by the root record's sp= tag, if present."
else
  bad "No DMARC on $SUB or $DOMAIN"
  echo "        Add: TXT  _dmarc.$SUB  \"v=DMARC1; p=none; rua=mailto:dmarc@$DOMAIN; pct=100; fo=1\""
fi

section "5. A / CNAME — can the subdomain resolve?"
A=$(dig +short A "$SUB" | head -1)
C=$(dig +short CNAME "$SUB" | head -1)
if [ -n "$A" ] || [ -n "$C" ]; then
  ok "Resolves: ${A:-$C}"
else
  warn "No A or CNAME on $SUB. Mail still works via MX,"
  echo "        but some spam filters look for a resolvable host."
  echo "        Optional: CNAME $SUB -> ghs.google.com"
fi

section "SUMMARY"
printf '  %d passed, %d failed\n' "$PASS" "$FAIL"
if [ "$FAIL" -eq 0 ]; then
  printf '\n  \033[32mDNS is clean.\033[0m Next: send a real email to\n'
  printf '  check-auth@verifier.port25.com and confirm all three pass there.\n'
  printf '  DNS looking right is not the same as DKIM actually signing.\n\n'
  exit 0
else
  printf '\n  \033[31mFix the failures above before warming.\033[0m\n'
  printf '  Sending on broken auth burns the domain before it has any reputation.\n\n'
  exit 1
fi
