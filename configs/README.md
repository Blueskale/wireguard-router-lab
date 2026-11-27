# Sanitised examples

`router-a/network` and `router-b/network` are IPv4-focused UCI examples reconstructed from the saved guest files. Unique DHCP identifiers and generated IPv6 prefixes are omitted. They are not complete backups and do not configure a LAN-to-LAN VPN.

Each `firewall-vpn.uci` contains only the named VPN additions found on that router. Merge these additions into a fresh OpenWrt stock firewall with `uci -m import firewall`; do not replace the full firewall with this fragment. Existing stock DHCP and established-connection handling must remain available.

| Placeholder | Value to supply privately |
| --- | --- |
| `<ROUTER_A_PRIVATE_KEY>` | Newly generated Router A private key |
| `<ROUTER_B_PRIVATE_KEY>` | Newly generated Router B private key |
| `<ROUTER_A_PUBLIC_KEY>` | Public key derived from Router A private key |
| `<ROUTER_B_PUBLIC_KEY>` | Public key derived from Router B private key |

Private IPv4 addresses describe the isolated lab. If DHCP assigns different WAN addresses, update Router B's endpoint and Router A's source allowlist before testing. Keep the actual key-bearing files on each router only. Follow the [reproduction guide](../docs/reproduction.md) in order.
