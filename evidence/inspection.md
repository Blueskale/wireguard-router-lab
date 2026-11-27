# Inspection provenance

The documentation review inspected existing local materials read-only on 2026-11-27:

- The two VM definitions: adapter 1 is each router's internal LAN; adapter 2 is the shared VPN-LAB NAT Network. Both allocate 256 MB RAM and use 82540EM adapters.
- VirtualBox global NAT/DHCP settings: VPN-LAB uses 10.10.10.0/24 with DHCP enabled.
- Guest files read directly through read-only disk handles: `/etc/openwrt_release`, `/etc/config/network`, `/etc/config/firewall`, `/etc/config/dhcp`, `/etc/rc.local` and `/etc/apk/world`.
- Runtime log headers identify VirtualBox 7.1.18. Both logs contain reset transitions; these do not establish the tunnel's state after reboot.

Cryptographic key values were replaced before configuration content was displayed. No original private key, public key, password, DHCP identifier, MAC address, VM UUID, generated IPv6 prefix or host account path is included in the repository.

The published configurations are newly written, sanitised IPv4 examples. Original disks, VM definitions, raw logs and private inspection scripts are not included. Disk inspection was offline and cannot establish a live handshake or packet-loss result. Router contents may change independently if a VM is running.

## Primary-source gap

The owner's completion report must be the primary source for the original incident chronology and measured results. It was requested but unavailable at preparation time. The project brief supplies owner-reported successes, which are labelled accordingly. No screenshots or output have been reconstructed as if they were original evidence.
