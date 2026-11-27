#!/bin/sh
# Read-only status and five ping probes; run on a new reproduction router.
set -eu
case "${1-}" in
    10.20.20.1|10.20.20.2) peer_ip=$1 ;;
    *) printf 'Usage: %s 10.20.20.1|10.20.20.2\n' "$0" >&2; exit 2 ;;
esac
for tool in wg ping date awk; do
    command -v "$tool" >/dev/null 2>&1 || { printf 'Missing tool: %s\n' "$tool" >&2; exit 2; }
done
printf 'UTC: '; date -u '+%Y-%m-%dT%H:%M:%SZ'
# This wg subcommand emits peer public keys and timestamps, never private keys.
# Do not print its raw output; display only the calculated age.
handshakes=$(wg show wg0 latest-handshakes) || exit 1
now=$(date +%s)
printf '%s\n' "$handshakes" | awk -v now="$now" '
    NF == 2 {
        count++
        if ($2 == 0) { print "Peer [redacted]: no handshake"; bad=1 }
        else {
            age=now-$2
            printf "Peer [redacted]: handshake age %.0f seconds\n", age
            if (age < 0 || age > 180) bad=1
        }
    }
    END { if (count != 1 || bad) exit 1 }
' || { printf 'Expected one peer with a handshake no older than 180 seconds.\n' >&2; exit 1; }
# wg0 selects the tunnel interface as the source for this router-address test.
if ping_output=$(ping -I wg0 -c 5 -W 3 "$peer_ip" 2>&1); then
    printf '%s\n' "$ping_output"
else
    printf '%s\n' "$ping_output"; exit 1
fi
printf '%s\n' "$ping_output" | awk '
    /packet loss/ {
        for (i=1; i<=NF; i++) if ($i == "packet" && i>1) {
            value=$(i-1); gsub(/%/, "", value)
            if (value == "0") good=1
        }
    }
    END { if (!good) exit 1 }
' || { printf 'Ping sample did not establish zero packet loss.\n' >&2; exit 1; }
printf 'PASS: recent handshake and zero loss in this five-packet sample.\n'
