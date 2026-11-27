# Reproduce the lab

Run this procedure on **new VMs with new disks and keys**. The existing working routers were inspected read-only and must remain unchanged. Configuration examples were reviewed against saved files; this documentation session did not execute a fresh lab build.

## 1. Prerequisites

- An x86-64 host with hardware virtualisation enabled; the original host was Intel macOS.
- VirtualBox; the inspected runtime logs identify 7.1.18. Other versions may change labels or commands.
- OpenWrt 25.12.6 x86/64 `generic-ext4-combined.img.gz`, matching the inspected non-EFI image.
- Internet access from the new guests for package installation.
- At least 512 MB RAM for the two 256 MB VMs, plus host overhead. More guest memory may help package installation.
- Console access and basic shell/UCI familiarity.

Obtain VirtualBox from https://www.virtualbox.org/ and the matching OpenWrt image and checksum/signature files from https://downloads.openwrt.org/releases/25.12.6/targets/x86/64/ . Follow the upstream signature verification instructions at https://openwrt.org/docs/guide-user/security/signatures . If the exact release is unavailable, record the substituted version and revalidate it; do not silently call it an exact reproduction.

Compare the image's SHA-256 with the authenticated upstream manifest before use. Do not use the locally observed filename alone as proof of authenticity.

## 2. Create independent virtual disks

In a new local lab directory, decompress the verified image and convert it twice:

```sh
gunzip -k openwrt-25.12.6-x86-64-generic-ext4-combined.img.gz
VBoxManage convertfromraw openwrt-25.12.6-x86-64-generic-ext4-combined.img Router-A-Repro.vdi --format VDI
VBoxManage convertfromraw openwrt-25.12.6-x86-64-generic-ext4-combined.img Router-B-Repro.vdi --format VDI
```

Use a separate disk for each VM. Never attach the existing working disks, share a writable disk between guests or commit disk images to Git.

## 3. Configure VirtualBox

In Network Manager, create a **NAT Network**, not individual per-VM NAT:

| Setting | Value |
| --- | --- |
| Name | VPN-LAB-Repro |
| IPv4 network | 10.10.10.0/24 |
| DHCP | Enabled |
| IPv6 | Disabled for this exercise |

The original name was `VPN-LAB`. The reproduction uses a new name to avoid altering that network. If the host or another active lab already uses 10.10.10.0/24 and routing conflicts occur, choose an unused private /24 and update all WAN references. Do not edit the original NAT network.

Create `Router-A-Repro` and `Router-B-Repro`, type Linux / Other Linux (64-bit), 256 MB RAM each, BIOS boot (EFI disabled), and attach their new disks to SATA port 0. Disable unnecessary boot media. Use these adapter settings, with cable connected:

| Adapter | Router A | Router B |
| --- | --- | --- |
| 1, Intel PRO/1000 MT Desktop | Internal Network `LAN-A-Repro` | Internal Network `LAN-B-Repro` |
| 2, Intel PRO/1000 MT Desktop | NAT Network `VPN-LAB-Repro` | NAT Network `VPN-LAB-Repro` |

No host-only adapter or host UDP port-forward is required. Start the VMs and use their consoles. Confirm `eth0` and `eth1` with `ip link`; adapter order must match the table.

## 4. Set LAN and WAN, then install WireGuard

Set a unique local administrative password with `passwd`; do not record it in screenshots. On Router A:

```sh
uci set network.lan.ipaddr='192.168.1.1'
uci set network.lan.netmask='255.255.255.0'
uci set network.wan='interface'
uci set network.wan.device='eth1'
uci set network.wan.proto='dhcp'
uci commit network
/etc/init.d/network restart
```

On Router B, use the same commands with `network.lan.ipaddr='192.168.2.1'`. Keep the factory `br-lan` binding to `eth0`; verify it with `uci show network`. If the image uses a different binding, correct it at the console before proceeding.

On **both** routers:

```sh
ifstatus wan
ip -4 addr show dev eth1
ip -4 route
apk update
apk add kmod-wireguard wireguard-tools
/etc/init.d/network restart
```

The network restart reloads netifd after package installation, addressing a fault reported in the original practical. Wait for the OpenWrt console prompt before typing; premature keyboard input caused the original Router B to enter GRUB. Use short, individual commands to avoid the reported VirtualBox keyboard-injection truncation.

OpenWrt 25.12 uses APK. Older releases may use `opkg`; this guide targets the inspected version. Do not install kernel modules from an unrelated release. LuCI's WireGuard protocol package is optional; the command-line procedure does not require it.

Check Internet reachability and DNS if package installation fails. Record each actual WAN lease. The saved configuration references A=`10.10.10.4`, B=`10.10.10.5`, but a fresh DHCP server may assign different addresses. Substitute your leases in the endpoint and source allowlist. For reliable repeated reboots, arrange DHCP reservations in the **new** NAT network, or otherwise ensure leases stay stable; document any deliberate change from the original DHCP setup.

## 5. Generate fresh keys privately

On each router, separately:

```sh
umask 077
mkdir -p /root/wireguard
chmod 700 /root/wireguard
wg genkey > /root/wireguard/private.key
wg pubkey < /root/wireguard/private.key > /root/wireguard/public.key
chmod 600 /root/wireguard/*.key
```

Exchange only `public.key` between the new routers through your local console or another trusted local channel. Save the other router's public key as `/root/wireguard/peer-public.key`. Never display, paste into chat, photograph or commit a private key. Do not reuse the original lab keys.

## 6. Apply router-specific network examples

Using the VM console or a disposable management VM on the corresponding internal LAN, transfer the appropriate `configs/router-a/network` or `configs/router-b/network` example to `/root/network.example` inside the new router. A management VM must have a NIC on `LAN-A-Repro` or `LAN-B-Repro` and an address in that LAN; the host itself is not attached to an Internal Network. This optional management VM is a reproduction aid, not part of the completed two-router test claim.

The example replaces the new VM's network package. Back up the new VM locally first; backups become sensitive once keys are configured:

```sh
umask 077
cp /etc/config/network /root/network.before-lab
cp /etc/config/firewall /root/firewall.before-lab
uci import network < /root/network.example
uci set network.wg0.private_key="$(cat /root/wireguard/private.key)"
```

On Router A:

```sh
uci set network.peer_b.public_key="$(cat /root/wireguard/peer-public.key)"
```

On Router B:

```sh
uci set network.peer_a.public_key="$(cat /root/wireguard/peer-public.key)"
# Replace this address if Router A received a different lease.
uci set network.peer_a.endpoint_host='10.10.10.4'
```

On both routers, verify that both key files are nonempty and the correct peer key was exchanged. Commit without dumping key-bearing UCI output:

```sh
uci commit network
chmod 600 /etc/config/network
```

The imported examples contain no generated IPv6 identity and focus on IPv4. They use `10.20.20.1/24` and `10.20.20.2/24`, with only the opposite /32 in AllowedIPs. Do not add `0.0.0.0/0` or a LAN subnet for this exercise.

## 7. Add firewall rules and activate

Transfer the matching `firewall-vpn.uci` fragment to `/root/firewall-vpn.uci`. Merge on both new routers:

```sh
uci -m import firewall < /root/firewall-vpn.uci
```

On Router A only, adjust Router B's WAN source address if necessary:

```sh
uci set firewall.wg_in.src_ip='10.10.10.5'
```

On both:

```sh
uci commit firewall
fw4 check
# Continue only if the check succeeded.
/etc/init.d/firewall restart
/etc/init.d/network restart
```

Keep the VirtualBox console open. Do not enable SSH or LuCI from the WAN or VPN just to simplify administration. For rollback on a new VM, restore its `/root/network.before-lab` and `/root/firewall.before-lab` through the console and restart the respective services.

## 8. Verify and document

Follow [verification](verification.md). Confirm bidirectional pings, recent authenticated handshakes and recovery after a deliberate reboot of each **new** router. Keep the original routers untouched. Stable endpoint addressing is required for the source-restricted firewall to survive DHCP changes.

Capture real results with packet counts, timestamps and test conditions. Sanitise keys, device identifiers, host paths and account information before adding evidence. A successful tunnel-address ping does not prove connectivity between LAN hosts.
