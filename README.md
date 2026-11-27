# WireGuard router lab

An OpenWrt router-to-router VPN laboratory built in VirtualBox by [Blueskale](https://github.com/Blueskale).

Two virtual routers use WireGuard over a shared virtual WAN. The project documents interface configuration, peer authentication, firewall isolation and a reproducible verification procedure.

```mermaid
flowchart LR
    LA["LAN-A · 192.168.1.0/24"] --- A["Router A · server<br/>wg0: 10.20.20.1/24"]
    A --- WAN["VPN-LAB · NAT network<br/>10.10.10.0/24 · UDP 51820"]
    WAN --- B["Router B · client<br/>wg0: 10.20.20.2/24"]
    B --- LB["LAN-B · 192.168.2.0/24"]
    A -. "WireGuard: router tunnel addresses only" .-> B
```

The LAN links show attached virtual networks, not demonstrated traffic between LAN hosts. Both routers ran on one Intel Mac; physical routers and geographically separated networks were not tested.

## Status

Saved VM settings and router files confirm OpenWrt 25.12.6, two isolated LANs, WireGuard peer configuration, a 25-second client keepalive and restricted VPN firewall rules. Successful handshakes, zero packet loss and recovery after reboot are **owner-reported outcomes**; the completion report and original test captures have not yet been supplied for this documentation review. See [verification and evidence limits](docs/verification.md).

LAN-to-LAN forwarding, remote Internet deployment, IPv6 VPN traffic and performance benchmarking are future extensions.

## Documentation

- [Objectives and architecture](docs/architecture.md)
- [Step-by-step reproduction](docs/reproduction.md), including installation and VirtualBox setup
- [Firewall policy](docs/firewall.md)
- [Verification procedure and results](docs/verification.md)
- [Troubleshooting and evidence gaps](docs/troubleshooting.md)
- [Source provenance](evidence/inspection.md) and [screenshot requirements](evidence/screenshots/README.md)
- [Security and publishing checks](SECURITY.md)

[Example configurations](configs/README.md) contain placeholders for every cryptographic key. Apply them only to newly created lab VMs.

## Attribution and license

The owner completed the practical with AI-assisted configuration and troubleshooting. AI also assisted with read-only inspection and preparation of this repository. The documentation distinguishes saved configuration, owner-reported results and independently observed evidence.

Original documentation and scripts are available under the [MIT License](LICENSE). OpenWrt, WireGuard and VirtualBox retain their respective licenses; their software and VM images are not distributed here.
