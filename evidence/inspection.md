# Inspection provenance

The documentation review inspected existing local materials read-only on 2026-11-27:

- The two VM definitions: adapter 1 is each router's internal LAN; adapter 2 is the shared VPN-LAB NAT Network. Both allocate 256 MB RAM and use 82540EM adapters.
- VirtualBox global NAT/DHCP settings: VPN-LAB uses 10.10.10.0/24 with DHCP enabled.
- Guest files read directly through read-only disk handles: `/etc/openwrt_release`, `/etc/config/network`, `/etc/config/firewall`, `/etc/config/dhcp`, `/etc/rc.local` and `/etc/apk/world`.
- Runtime log headers identify VirtualBox 7.1.18. Both logs contain reset transitions; these do not establish the tunnel's state after reboot.

Cryptographic key values were replaced before configuration content was displayed. No original private key, public key, password, DHCP identifier, MAC address, VM UUID, generated IPv6 prefix or host account path is included in the repository.

The published configurations are newly written, sanitised IPv4 examples. Original disks, VM definitions, raw logs and private inspection scripts are not included. Disk inspection was offline and cannot establish a live handshake or packet-loss result. Router contents may change independently if a VM is running.

## Report provenance

The owner subsequently supplied results and troubleshooting from Claude's completion report dated November 27, 2026. That summary is the primary source for the actual incident history, live handshakes, 4/4 replies and zero loss in each direction, approximately 2.1 ms average latency, and recovery after both routers rebooted. It is recorded in the [completion report](../docs/completion-report.md).

Codex's independent observations remain limited to the earlier read-only inspection of saved files and logs. The supplied summary is not a raw transcript; original screenshots and terminal output remain unavailable. No screenshot or command output has been reconstructed as original evidence.
