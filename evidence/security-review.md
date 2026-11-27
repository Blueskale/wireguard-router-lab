# Security review

Review date: 2026-11-27.

## Publication contents

Only original Markdown documentation, MIT license text, sanitised UCI examples, a diagnostic shell script and a local Python secret scanner are intended for publication. All key fields in examples use explicit placeholders. No screenshot is included, so no claim of pixel/OCR redaction is made.

Excluded: VM disks and snapshots, VM definitions and UUIDs, raw router exports, raw reports/logs, passwords, private/public WireGuard keys, MAC addresses, generated DHCP/IPv6 identifiers and host account paths. Git author identity uses the requested public handle and a GitHub noreply address.

## Checks executed

- Read-only inspection used file handles opened without write access. No guest configuration command, restart or reboot was sent to the original routers.
- Original VM definitions and disks were compared against a local hash/mtime baseline after documentation preparation; no differences were observed.
- Actual source cryptographic keys were compared in memory against every staged blob; none appeared. Values were not printed or saved in the repository.
- The staged Git blobs were scanned with `scripts/scan-secrets.py --staged` and passed without matching secret patterns, prohibited artifacts or binary content.
- Every staged file and the complete staged diff were reviewed; `git diff --cached --check` passed.
- Local links and Python/shell syntax were checked. Synthetic checks confirmed that the scanner rejects key/token/password/binary fixtures, and the diagnostic script fails on missing/stale handshakes or packet loss while suppressing peer text.

These are repository and tooling checks, not a fresh VPN test. The secret scanner is a local heuristic; a dedicated third-party scanner was not available in the environment. No actual keys were used in synthetic checks.

## Completion-report update review

The supplied Claude summary was reviewed for sensitive content and incorporated without keys, credentials, screenshots or raw command output. Staged and tracked-file secret scans, local Markdown link checks, shell/Python syntax checks and the existing diagnostic-tool checks passed again. No router, system DNS or VPN settings were changed during the update; the example configurations and scripts remain unchanged.

Non-destructive network checks found name-resolution failures for `api.github.com`, `github.com` and an unrelated domain. `scutil` exposed no DNS/network information inside the restricted execution session; this does not establish a fault in the host's DNS configuration. The session policy declares restricted networking. Consequently, the CLI's reported authentication failure is inconclusive until GitHub can be reached through permitted execution.

## Remaining work

The owner-supplied summary of Claude's completion report has been incorporated with attribution. Original terminal captures and screenshots remain unavailable; any later additions require sensitive-content review. GitHub DNS/network access failed, so authentication, repository-name availability, remote creation and push have not been verified. No remote URL is presented as a published repository.
