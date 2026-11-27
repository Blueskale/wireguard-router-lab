# Verification and results

## Evidence status

Review date: 2026-11-27. No network configuration or reboot was performed on the original routers during documentation.

| Check | Evidence source | Result / interpretation |
| --- | --- | --- |
| OpenWrt and WireGuard packages | Codex read-only guest release/package inspection | Saved OpenWrt 25.12.6 and WireGuard package metadata inspected |
| Interfaces, peers, endpoint and firewall | Codex read-only UCI and VM inspection | Saved configuration inspected; not a live operational test |
| Tunnel establishment and recent handshakes | Claude's November 27, 2026 report, supplied by owner | Successful; verified live by Claude on both routers |
| Router A → Router B | Claude's reported live ping test | 4/4 replies; 0% packet loss |
| Router B → Router A | Claude's reported live ping test | 4/4 replies; 0% packet loss |
| Average tunnel latency | Claude's reported live results | Approximately 2.1 ms; directional breakdown not supplied |
| Automatic reconnection after both reboots | Claude's reported live verification | Both routers re-established the VPN automatically; recovery duration not supplied |
| UCI persistence and firewall protections | Claude's report; final files separately inspected by Codex | Configuration saved; firewall remained enabled |
| Physical or geographically separate routers | Outside completed scope | Not tested |
| LAN-host-to-LAN-host routing | Explicitly excluded in report; no LAN AllowedIPs/forwarding in saved files | Not implemented or tested |

The [completion report](completion-report.md) records the supplied source summary. Original screenshots and raw test output have not been supplied. Codex has not independently observed the reported handshakes, ping results, latency or reboot recovery. Reset transitions in VM logs alone do not prove VPN recovery. No exact handshake timestamp, transfer byte count or recovery duration is claimed.

## Procedure on reproduction VMs

On Router A:

```sh
sh /root/verify-router.sh 10.20.20.2
```

On Router B:

```sh
sh /root/verify-router.sh 10.20.20.1
```

After activating the tunnel, allow up to 30 seconds for the client keepalive to initiate a handshake. Copy [verify-router.sh](../scripts/verify-router.sh) to the new router first. It reads status and sends five ICMP probes; it changes no configuration. It suppresses peer key text and fails if no recent handshake is available or ping reports loss. The five-packet sample is a proposed reproduction check, **not** Claude's original four-packet samples.

For deeper local inspection, use `wg show wg0`, `ifstatus wg0`, `ip -4 route` and `logread`. Do not use `wg showconf`, `wg show all dump` or `uci show network` for publishable evidence: those can reveal private keys. Ordinary `wg show` hides the private key but still exposes public keys and endpoints; redact those before publishing.

## Reboot recovery check

Only on the new reproduction VMs:

1. Record a successful test in each direction and the starting time.
2. From the console, reboot Router B. Wait for it to finish booting and acquire its WAN lease.
3. Confirm the endpoint and source allowlist still match the new leases.
4. Run the verification script on both sides. Require a new nonzero handshake timestamp and zero packet loss after convergence.
5. Repeat with Router A rebooted. Record the recovery duration separately for each test.

An intentional reboot interrupts service; zero packet loss refers to each defined **post-convergence** ping sample, not uninterrupted service through the reboot. Persistent configuration and keepalive are consistent with recovery but do not prove it. Keepalive also does not repair an incorrect endpoint or source allowlist.

## Evidence to retain for future reproductions

For each direction and reboot case, record actual UTC time, firmware version, packet count, received count, loss percentage, recent handshake age and recovery duration. Link the corresponding sanitised original capture. Keep any failures and retests rather than selecting only successful output.
