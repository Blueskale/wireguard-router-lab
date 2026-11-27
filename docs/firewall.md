# Firewall configuration

The inspected routers use firewall4. UCI configuration is compiled to nftables rules. The examples preserve a fresh installation's stock firewall and add only the VPN sections.

| Traffic | Router A | Router B |
| --- | --- | --- |
| WAN → router, WireGuard UDP 51820 | Allow source 10.10.10.5 | No additional inbound listener rule |
| VPN → router, ICMP echo request | Allow | Allow |
| Other VPN → router traffic | Reject | Reject |
| Router → VPN | Accept | Accept |
| VPN transit / forwarding | Reject | Reject |
| LAN → WAN | Stock forwarding | Stock forwarding |
| WAN masquerading | Enabled in stock WAN zone | Enabled in stock WAN zone |

Router B initiates outbound traffic through its WAN; stock conntrack handling permits the corresponding response. Router A's `wg_in` rule is an **input** rule: it terminates at the router, with no destination zone and no DNAT/port-forward. A VirtualBox host port-forward is unnecessary because both guests share the same NAT Network.

WireGuard authentication is still required after the source-address firewall check. An IP allowlist does not replace peer keys. With DHCP, Router B's changed WAN address can invalidate the allowlist; Router A's changed WAN address can invalidate the client endpoint.

The original stock firewall also contains DHCP, ICMP, IPv6 and IPsec-related defaults. Their presence does not establish IPv6 or IPsec VPN testing. The reproduction retains those defaults rather than publishing an incomplete replacement file.

## Apply and inspect on new VMs

Use the router-specific fragment after configuring keys, as described in [reproduction](reproduction.md):

```sh
uci -m import firewall < /root/firewall-vpn.uci
uci commit firewall
fw4 check
/etc/init.d/firewall restart
```

`fw4 check` must succeed before restart. If it fails, correct the fragment or restore the private local backup through the VM console. Inspect with `uci show firewall` and `nft list ruleset` locally; do not publish raw output without checking it for identifying addresses.

No LAN↔VPN forwarding or VPN NAT is present. Adding these would be a separate extension requiring a new policy and validation.
