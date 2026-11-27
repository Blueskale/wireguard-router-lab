# Troubleshooting log

## Original practical: source record pending

The requested completion report has not been located or supplied. Saved files show the final choices below, but they do not establish which failures occurred, their order or how they were resolved. An actual incident log must be reconciled with the primary report before it can be presented as the history of the completed practical.

| Observed final configuration | What it establishes |
| --- | --- |
| Adapter 1 on distinct internal LANs; adapter 2 on shared VPN-LAB | Final interface/network separation |
| LAN A 192.168.1.1/24; LAN B 192.168.2.1/24 | Final non-overlapping LAN addressing |
| Server WAN rule restricts UDP 51820 to Router B's expected lease | Final listener access policy |
| Both VPN zones reject input except ICMP echo requests | Final policy permitting tunnel ping tests |
| Router B endpoint and 25-second keepalive | Final initiation and keepalive settings |

These are configuration observations, not invented troubleshooting incidents.

## Documentation-session issues actually encountered

| Problem | Diagnosis and action | Outcome |
| --- | --- | --- |
| VBoxManage could not create its VirtualBox object | `NS_ERROR_SOCKET_FAIL` / IPC daemon socket error in the restricted session; used read-only XML/log inspection and read-only guest-filesystem inspection instead | Saved configuration recovered without router changes; live console capture remains unavailable |
| GitHub checks failed | CLI reported login failure; a separate HTTPS request could not resolve api.github.com | Repository availability, authentication and publishing remain unverified; no remote repository creation claimed |
| Completion report and screenshots missing | Searched lab-related local filenames and requested the source from the owner | Primary-source reconciliation and original screenshots pending |

## Diagnostic playbook for a reproduction

The following are possible faults to check, **not claims about original incidents**.

| Symptom | Check | Corrective action on new VMs |
| --- | --- | --- |
| No WAN lease / no package access | `ifstatus wan`, eth1 attachment, NAT Network DHCP and DNS | Correct the new VM adapter or DHCP setup; confirm reachability before installing packages |
| No handshake | Endpoint lease, UDP 51820 rule source, exchanged peer public keys | Correct addresses and peer mapping; never publish keys while investigating |
| Handshake succeeds, ping fails | Opposite tunnel /32 in AllowedIPs, wg0 addresses, VPN ICMP rule | Restore the documented /24 addresses, peer /32 and explicit echo rule |
| Tunnel fails after reboot | New WAN leases versus endpoint and source allowlist | Restore expected addressing or reserve leases in the new NAT network; recheck handshake |
| LAN hosts cannot reach each other | LAN prefixes absent from AllowedIPs; no LAN↔VPN forwarding | Expected for current scope; design and test a separate LAN-to-LAN extension |
| Large transfers stall | Path MTU and fragmentation; reproduce with measured packet sizes | Investigate and document before changing MTU; no such original failure is asserted |
