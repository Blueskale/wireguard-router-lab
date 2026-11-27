# Original screenshots pending

No relevant original lab screenshot was available during preparation. No simulated terminal screenshot or generated image is presented as proof.

Claude's reported results are documented in the [completion report](../../docs/completion-report.md). If original captures are supplied later, select only relevant regions:

1. Router A's WireGuard status with successful latest handshake.
2. Router B's matching WireGuard status.
3. Actual bidirectional ping results with visible packet totals and loss.
4. Actual post-reboot handshake and ping results, with test timing.
5. VirtualBox adapter settings showing the shared NAT Network and separate internal LANs.

Replace every visible cryptographic key with an opaque redaction, including public keys. Hide passwords, host/account names, home-directory paths, public IPs, MACs, UUIDs, browser tabs and unrelated windows. Never capture `wg showconf`, a key-bearing UCI network dump or QR codes. Crop or use opaque pixel replacement; blur alone is unsuitable.

Export a flattened PNG, strip metadata and inspect both the pixels and OCR output before staging. A text secret scanner cannot inspect image pixels. Keep originals and editable redaction layers outside the repository. Give each accepted image a caption stating the actual test, date, direction and redactions.
