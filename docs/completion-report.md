# Laboratory completion report

**Reported completion date:** November 27, 2026.

**Source:** The owner's supplied summary of Claude's completion report and live verification. This document records that summary; it is not a verbatim Claude transcript or a new live test by Codex.

## Completed functionality

Two virtual OpenWrt routers established a WireGuard VPN across their shared VirtualBox laboratory WAN. Claude reported the following live results:

| Test | Reported result |
| --- | --- |
| WireGuard authentication | Successful tunnel establishment; recent handshakes on both routers |
| Router A → Router B tunnel ping | 4/4 replies; 0% packet loss |
| Router B → Router A tunnel ping | 4/4 replies; 0% packet loss |
| Average tunnel latency | Approximately 2.1 ms |
| Reboot recovery | Both routers rebooted and automatically re-established the VPN |
| Persistence | Configuration saved using OpenWrt UCI |
| Firewall state | Protections remained enabled |
| Server WAN acceptance | Router A accepted UDP 51820 from Router B's laboratory WAN address |
| Tunnel ICMP | Both tunnel firewall zones permitted ICMP echo requests |

The latency figure is an approximate reported average; no per-direction timing breakdown, jitter, throughput or extended loss measurement was supplied. Zero loss describes the two four-packet samples and does not establish uninterrupted service during reboot. Recovery time and reboot order were not specified.

## Troubleshooting resolved

The reported practical encountered a missing WAN WireGuard acceptance rule, screenshot-based public-key transcription errors, a required netifd restart after package installation, a truncated keyboard-injected firewall command and premature input at GRUB during reboot. Their causes and resolutions are recorded in the [actual troubleshooting log](troubleshooting.md).

## Independent read-only inspection

Codex inspected saved VM definitions, VirtualBox network settings, runtime log headers and guest configuration/package files. This independently established OpenWrt 25.12.6, separate LANs, the shared NAT Network, tunnel addresses, peer configuration, a 25-second client keepalive and the saved firewall policy. See [inspection provenance](../evidence/inspection.md).

Saved configuration supports those configuration findings but does not prove live authentication, packet loss, latency or automatic recovery. Those operational results remain attributed to Claude's report. Codex did not modify or reboot the working routers.

## Scope and evidence limits

- LAN-to-LAN forwarding was neither implemented nor tested.
- Physical routers and geographically separated networks were not tested.
- External Internet deployment, IPv6 VPN traffic and performance benchmarking remain future extensions.
- Original terminal captures and screenshots have not been supplied. No screenshot or terminal output has been fabricated.

The [verification guide](verification.md) provides a separate procedure for new reproduction VMs. Its five-packet diagnostic sample must not be confused with Claude's original four-packet results.
