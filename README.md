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

Claude's completion report dated November 27, 2026, as supplied by the owner, reports recent handshakes on both routers, **4/4 ping replies with 0% loss in each direction**, approximately **2.1 ms average tunnel latency**, and automatic reconnection after both routers rebooted. UCI configuration persisted and firewall protections remained enabled.

Codex independently inspected saved VM settings and guest files read-only, confirming OpenWrt 25.12.6, interface/peer settings and firewall rules. Codex did not repeat the live tests. See the [completion report](docs/completion-report.md) and [verification provenance](docs/verification.md).

LAN-to-LAN forwarding, remote Internet deployment, IPv6 VPN traffic and performance benchmarking are future extensions.

## Documentation

- [Objectives and architecture](docs/architecture.md)
- [Step-by-step reproduction](docs/reproduction.md), including installation and VirtualBox setup
- [Firewall policy](docs/firewall.md)
- [Verification procedure and results](docs/verification.md)
- [Actual troubleshooting history](docs/troubleshooting.md)
- [Source provenance](evidence/inspection.md) and [screenshot requirements](evidence/screenshots/README.md)
- [Security and publishing checks](SECURITY.md)

[Example configurations](configs/README.md) contain placeholders for every cryptographic key. Apply them only to newly created lab VMs.

## Attribution and license

The owner completed the practical with Claude-assisted configuration and troubleshooting. Codex prepared this repository using read-only inspection and the owner-supplied account of Claude's live verification.

Original documentation and scripts are available under the [MIT License](LICENSE). OpenWrt, WireGuard and VirtualBox retain their respective licenses; their software and VM images are not distributed here.
