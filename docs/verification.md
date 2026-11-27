# Verification and results

## Evidence status

Review date: 2026-11-27. No network configuration or reboot was performed on the original routers during documentation.

| Check | Current evidence | Interpretation |
| --- | --- | --- |
| OpenWrt and WireGuard packages | Saved release and APK metadata on both disks | Independently inspected |
| Interface, peer, endpoint and firewall configuration | Saved UCI files on both disks | Independently inspected; not live operational state |
| Successful WireGuard handshakes | Owner's project brief specifies success | Owner-reported; original output/report pending |
| Zero packet loss | Owner's project brief specifies success | Owner-reported; counts, duration and direction pending |
| Automatic reconnection after reboot | Owner's project brief specifies success; VM logs contain reset transitions | Owner-reported; reset logs alone do not prove VPN recovery |
| Physical or geographically separate routers | No evidence; outside scope | Not tested |
| LAN-host-to-LAN-host routing | No forwarding or LAN AllowedIPs configured | Not demonstrated; future work |

The primary completion report was requested but was not available for this review. No handshake age, byte count, packet count or recovery duration has been invented. Original screenshots have not been provided. Saved configuration cannot establish zero loss or a successful handshake.

## Procedure on reproduction VMs

On Router A:

```sh
sh /root/verify-router.sh 10.20.20.2
```

On Router B:

```sh
sh /root/verify-router.sh 10.20.20.1
```

After activating the tunnel, allow up to 30 seconds for the client keepalive to initiate a handshake. Copy [verify-router.sh](../scripts/verify-router.sh) to the new router first. It reads status and sends five ICMP probes; it changes no configuration. It suppresses peer key text and fails if no recent handshake is available or ping reports loss. The five-packet sample is a proposed reproduction check, **not** the original result's unspecified sample size.

For deeper local inspection, use `wg show wg0`, `ifstatus wg0`, `ip -4 route` and `logread`. Do not use `wg showconf`, `wg show all dump` or `uci show network` for publishable evidence: those can reveal private keys. Ordinary `wg show` hides the private key but still exposes public keys and endpoints; redact those before publishing.

## Reboot recovery check

Only on the new reproduction VMs:

1. Record a successful test in each direction and the starting time.
2. From the console, reboot Router B. Wait for it to finish booting and acquire its WAN lease.
3. Confirm the endpoint and source allowlist still match the new leases.
4. Run the verification script on both sides. Require a new nonzero handshake timestamp and zero packet loss after convergence.
5. Repeat with Router A rebooted. Record the recovery duration separately for each test.

An intentional reboot interrupts service; zero packet loss refers to each defined **post-convergence** ping sample, not uninterrupted service through the reboot. Persistent configuration and keepalive are consistent with recovery but do not prove it. Keepalive also does not repair an incorrect endpoint or source allowlist.

## Acceptance record to attach with the completion report

For each direction and reboot case, record actual UTC time, firmware version, packet count, received count, loss percentage, recent handshake age and recovery duration. Link the corresponding sanitised original capture. Keep any failures and retests rather than selecting only successful output.
