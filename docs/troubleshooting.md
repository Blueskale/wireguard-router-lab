# Troubleshooting log

## Actual laboratory history

Source: the owner's supplied account of Claude's November 27, 2026 completion report. Claude reported these incidents and live resolutions; Codex did not observe or repeat them. The list preserves the supplied history without inventing timestamps or command output.

1. **Router A rejected incoming WireGuard traffic.** Its WAN firewall lacked the necessary acceptance rule. Adding a WAN input rule accepting UDP 51820 from Router B's laboratory WAN address resolved that firewall obstacle. The final saved rule references `10.10.10.5`.
2. **Both public keys had single-character transcription errors.** Visually similar characters in screenshots were confused: lowercase `l` versus digit `1`, and uppercase `O` versus digit `0`. The supplied report does not assign a particular character pair to a particular router.
3. **Correcting the public keys restored authentication.** After the transcription errors were corrected, WireGuard authenticated successfully and recent handshakes were verified on both routers. The key values are not included here. For reproduction, transfer public-key files through a trusted local channel instead of retyping them from screenshots.
4. **Saved interface configuration did not work immediately after package installation.** Restarting netifd after installing the WireGuard packages was necessary to activate the saved configuration. On new reproduction VMs, OpenWrt's `/etc/init.d/network restart` restarts the network service/netifd; keep console access available.
5. **A firewall rule was saved as an empty section.** A long VirtualBox keyboard injection command was truncated. Setting the rule's options individually resolved the issue. Use short commands and inspect the completed firewall section locally before committing and applying it.
6. **Router B entered the GRUB command line during reboot testing.** Keyboard input arrived before OpenWrt was ready. Resetting that VM and waiting for the OpenWrt prompt resolved the issue. This describes Claude's original recovery action; Codex did not reset the working VM.

Claude subsequently reported 4/4 tunnel ping replies in each direction, 0% loss, approximately 2.1 ms average latency, and automatic VPN recovery after both routers rebooted. See the [completion report](completion-report.md).

## Saved configuration corroboration

Codex's separate read-only inspection found the final WAN acceptance rule, VPN ICMP rules, public-key fields, peer settings and persistent UCI files. It did not independently validate the key values against a live handshake or reconstruct the transient faults from disk. Configuration corroboration and reported live outcomes are distinct evidence sources.

## Documentation-session access issues

| Problem | Non-destructive diagnosis/action | Status |
| --- | --- | --- |
| VBoxManage IPC unavailable | `NS_ERROR_SOCKET_FAIL`; used read-only XML, logs and guest-filesystem inspection | Configuration documented without router changes |
| Shell cannot reach GitHub | DNS lookups fail for GitHub and another domain; the execution session declares restricted networking | Authentication, name availability and publication require permitted network access |
| Completion report initially unavailable | Owner supplied Claude's dated results and troubleshooting summary | Incorporated with explicit attribution; original screenshots remain unavailable |

## Diagnostic playbook for a reproduction

The following are possible faults to check, not additional claims about original incidents.

| Symptom | Check | Corrective action on new VMs |
| --- | --- | --- |
| No WAN lease / no package access | `ifstatus wan`, eth1 attachment, NAT Network DHCP and DNS | Correct the new VM adapter or DHCP setup; confirm reachability before installing packages |
| No handshake | Endpoint lease, UDP 51820 source rule, exchanged peer public keys, netifd state | Correct addresses/peer mapping; restart the network service after package installation |
| Handshake succeeds, ping fails | Opposite tunnel /32 in AllowedIPs, wg0 addresses, VPN ICMP rule | Restore the documented /24 addresses, peer /32 and echo rule |
| Tunnel fails after reboot | New WAN leases versus endpoint and source allowlist | Restore expected addressing or reserve leases in the new NAT network; recheck handshake |
| LAN hosts cannot reach each other | LAN prefixes absent from AllowedIPs; no LAN↔VPN forwarding | Expected for current scope; design and test a separate extension |
| Large transfers stall | Path MTU and fragmentation | Investigate with measured packet sizes before changing MTU; no such original failure is asserted |
