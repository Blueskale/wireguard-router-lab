# Objectives and architecture

## Objectives

1. Build two lightweight OpenWrt routers in VirtualBox.
2. Establish an authenticated, encrypted WireGuard tunnel between router interfaces.
3. Permit tunnel ICMP while restricting other traffic into the VPN zone.
4. Verify handshakes, bidirectional reachability and recovery following reboot.
5. Record configuration and troubleshooting in a reusable portfolio project.

## Inspected environment

| Component | Saved configuration |
| --- | --- |
| Host | Intel macOS; one local host |
| VirtualBox | 7.1.18 r173720, from the VM runtime logs |
| Guest | OpenWrt 25.12.6, x86/64, r33311-981c978eff |
| Kernel | 6.12.112, from installed package metadata |
| Each VM | 256 MB RAM; Intel PRO/1000 MT Desktop (82540EM) adapters; SATA disk |
| Firewall | firewall4 / nftables |
| Packages | `kmod-wireguard`, `wireguard-tools` present in both APK world files |

A downloaded VirtualBox installer is not evidence of the version that ran the VMs. The runtime logs identify the version above.

## Address plan

| Role | Router A | Router B |
| --- | --- | --- |
| VM name | Router-A-Server | Router-B-Client |
| Adapter 1 / guest eth0 | Internal Network `LAN-A` | Internal Network `LAN-B` |
| LAN / br-lan | 192.168.1.1/24 | 192.168.2.1/24 |
| Adapter 2 / guest eth1 | NAT Network `VPN-LAB` | NAT Network `VPN-LAB` |
| WAN protocol | DHCP | DHCP |
| WAN address referenced by peer/rule | 10.10.10.4 | 10.10.10.5 |
| wg0 | 10.20.20.1/24 | 10.20.20.2/24 |
| Peer AllowedIPs | 10.20.20.2/32 | 10.20.20.1/32 |
| Listen / endpoint | UDP 51820 listener | Endpoint 10.10.10.4:51820 |
| PersistentKeepalive | Not set | 25 seconds |

The endpoint and firewall rule reference WAN addresses; offline files do not establish the current DHCP leases. The NAT network is 10.10.10.0/24 with DHCP enabled, DHCP server 10.10.10.3 and pool 10.10.10.4–10.10.10.254. Its gateway must be confirmed in a fresh deployment.

## Packet path

```mermaid
sequenceDiagram
    participant B as Router B (10.20.20.2)
    participant W as Virtual WAN (VPN-LAB)
    participant A as Router A (10.20.20.1)
    B->>W: Initiate WireGuard UDP to 10.10.10.4:51820
    W->>A: WAN input allowed only from 10.10.10.5
    A-->>B: Authenticated handshake response
    B->>A: Encrypted ICMP echo via wg0
    A-->>B: Encrypted ICMP reply
    Note over B,A: Client keepalive configured at 25 seconds
```

“Server” and “client” describe endpoint initiation, not a different WireGuard protocol role. Peer public keys authenticate each side. AllowedIPs associates decrypted source addresses and outbound destinations with a peer. The wg0 /24 creates an on-link tunnel subnet route; explicit peer route installation is not enabled in the inspected configuration.

The VPN zone has no forwarding relationship with either LAN or WAN. There is no full-tunnel route, LAN subnet in AllowedIPs or VPN masquerading. These settings support router tunnel-address tests, not a completed site-to-site LAN service.

## Future extensions

- Add distinct LAN subnets to peer AllowedIPs, explicit routes and narrowly scoped LAN↔VPN forwarding; validate with actual LAN hosts.
- Test external WAN traversal and changing endpoint addresses, then consider DDNS or fixed leases.
- Test physical hardware, separate Internet connections, IPv6 and MTU behavior.
- Measure throughput, latency and longer-duration loss with documented sample sizes.

None of these extensions is claimed as completed.
