# Extracted topology and addressing

This describes saved data in `Project (1).pkt`, SHA-256
`afd66e0a7409f5d53ba310f0c3dfdca5f9d908179587ca9e3eca5bfedcdfe366`,
Packet Tracer **8.2.2.0400**. It is the analysis candidate because it contains the
richest configuration, not a confirmed final submission. All three source files
remain unchanged. Links below are stored cables, not observed live link states.

```mermaid
flowchart TD
    MC["Main-campus switching"] --- M["Main gateway"]
    M ---|"10.20.1.0/30"| S["Small-campus router"]
    S --- SC["Small-campus switching"]
    M ---|"10.20.1.4/30"| I["ISP router"]
    I ---|"10.20.1.8/30"| R["Research router"]
    R --- RL["Research LAN: 10.20.250.0/24"]
    I --- E["Email server: 209.165.200.10"]
```

Main campus uses router subinterfaces for VLANs 10, 20, 30, 31, 40, 50, 60,
70, 80, 90 and 200. Small campus uses 10, 20, 30, 31, 40, 70, 80, 90,
100, 110 and 200. VLAN IDs are local campus roles; subnet numbers differ
between campuses. Router-on-a-stick and static routes are present in saved
configuration. The main and research routers contain IPsec configuration;
there is no executed proof that a VPN negotiates or protects traffic.

## Router interface addresses

| Device | Interface | Saved IPv4 address | VLAN tag |
| --- | --- | --- | --- |
| Router-Gateway-University | `GigabitEthernet0/0.10` | `10.20.10.1 255.255.255.0` | 10 |
| Router-Gateway-University | `GigabitEthernet0/0.20` | `10.20.20.1 255.255.255.0` | 20 |
| Router-Gateway-University | `GigabitEthernet0/0.30` | `10.20.30.1 255.255.255.0` | 30 |
| Router-Gateway-University | `GigabitEthernet0/0.31` | `10.20.31.1 255.255.255.0` | 31 |
| Router-Gateway-University | `GigabitEthernet0/0.40` | `10.20.40.1 255.255.255.0` | 40 |
| Router-Gateway-University | `GigabitEthernet0/0.50` | `10.20.50.1 255.255.255.0` | 50 |
| Router-Gateway-University | `GigabitEthernet0/0.60` | `10.20.60.1 255.255.255.0` | 60 |
| Router-Gateway-University | `GigabitEthernet0/0.70` | `10.20.70.1 255.255.255.0` | 70 |
| Router-Gateway-University | `GigabitEthernet0/0.80` | `10.20.80.1 255.255.255.0` | 80 |
| Router-Gateway-University | `GigabitEthernet0/0.90` | `10.20.90.1 255.255.255.0` | 90 |
| Router-Gateway-University | `GigabitEthernet0/0.200` | `10.20.200.1 255.255.255.0` | 200 |
| Router-Gateway-University | `Serial0/0/0` | `10.20.1.1 255.255.255.252` | — |
| Router-Gateway-University | `Serial0/0/1` | `10.20.1.5 255.255.255.252` | — |
| Router-Small-Campus | `GigabitEthernet0/0.10` | `10.20.15.1 255.255.255.0` | 10 |
| Router-Small-Campus | `GigabitEthernet0/0.20` | `10.20.25.1 255.255.255.0` | 20 |
| Router-Small-Campus | `GigabitEthernet0/0.30` | `10.20.35.1 255.255.255.0` | 30 |
| Router-Small-Campus | `GigabitEthernet0/0.31` | `10.20.36.1 255.255.255.0` | 31 |
| Router-Small-Campus | `GigabitEthernet0/0.40` | `10.20.45.1 255.255.255.0` | 40 |
| Router-Small-Campus | `GigabitEthernet0/0.70` | `10.20.75.1 255.255.255.0` | 70 |
| Router-Small-Campus | `GigabitEthernet0/0.80` | `10.20.85.1 255.255.255.0` | 80 |
| Router-Small-Campus | `GigabitEthernet0/0.90` | `10.20.95.1 255.255.255.0` | 90 |
| Router-Small-Campus | `GigabitEthernet0/0.100` | `10.20.105.1 255.255.255.0` | 100 |
| Router-Small-Campus | `GigabitEthernet0/0.110` | `10.20.115.1 255.255.255.0` | 110 |
| Router-Small-Campus | `GigabitEthernet0/0.200` | `10.20.205.1 255.255.255.0` | 200 |
| Router-Small-Campus | `Serial0/0/0` | `10.20.1.2 255.255.255.252` | — |
| Research Facility | `GigabitEthernet0/0` | `10.20.250.1 255.255.255.0` | — |
| Research Facility | `Serial0/0/0` | `10.20.1.10 255.255.255.252` | — |
| ISP | `GigabitEthernet0/0` | `209.165.200.1 255.255.255.0` | — |
| ISP | `Serial0/0/0` | `10.20.1.6 255.255.255.252` | — |
| ISP | `Serial0/0/1` | `10.20.1.9 255.255.255.252` | — |

## Stored cable map

| Device | Port | Peer | Peer port |
| --- | --- | --- | --- |
| SW-Build-A | `FastEthernet0/1` | SW-Main-Campus | `FastEthernet0/2` |
| SW-Build-B | `FastEthernet0/1` | SW-Main-Campus | `FastEthernet0/3` |
| SW-Build-C | `FastEthernet0/1` | SW-Main-Campus | `FastEthernet0/4` |
| SW-Bulid-D | `FastEthernet0/1` | SW-Small-Campus | `FastEthernet0/1` |
| SW-Small-Campus | `FastEthernet0/2` | SW-Library | `FastEthernet0/1` |
| SW-Build-C | `FastEthernet0/2` | Web Server | `FastEthernet0` |
| SW-Build-C | `FastEthernet0/3` | DHCP-Server | `FastEthernet0` |
| SW-Build-C | `FastEthernet0/4` | AAA | `FastEthernet0` |
| SW-Build-C | `FastEthernet0/5` | SysLog | `FastEthernet0` |
| Router-Gateway-University | `Serial0/0/0` | Router-Small-Campus | `Serial0/0/0` |
| Router-Gateway-University | `Serial0/0/1` | ISP | `Serial0/0/0` |
| ISP | `Serial0/0/1` | Research Facility | `Serial0/0/0` |
| Router-Small-Campus | `GigabitEthernet0/0` | SW-Small-Campus | `FastEthernet0/3` |
| Router-Gateway-University | `GigabitEthernet0/0` | SW-Main-Campus | `FastEthernet0/1` |
| Liberal_Arts_Student | `FastEthernet0` | SW-Bulid-D | `FastEthernet0/3` |
| SW-Build-B | `FastEthernet0/3` | SCI&ENG_Students | `FastEthernet0` |
| SW-Build-B | `FastEthernet0/4` | SCI&ENG_Staff | `FastEthernet0` |
| SW-Build-B | `FastEthernet0/5` | SCI&ENG_Faculty | `FastEthernet0` |
| SW-Build-B | `FastEthernet0/6` | SCI&ENG_DeptHeads | `FastEthernet0` |
| SW-Build-A | `FastEthernet0/4` | Business_Faculty | `FastEthernet0` |
| SW-Build-A | `FastEthernet0/5` | Business_Student | `FastEthernet0` |
| Adminstration (HR,Finance) | `FastEthernet0` | SW-Build-A | `FastEthernet0/3` |
| WLC_Main_Campus | `GigabitEthernet0` | SW-Build-C | `FastEthernet0/6` |
| Research Facility | `GigabitEthernet0/0` | Switch | `FastEthernet0/1` |
| Switch | `FastEthernet0/2` | ResearchPC | `FastEthernet0` |
| BuildB_AP | `GigabitEthernet0` | SW-Build-B | `FastEthernet0/2` |
| Library_AP | `GigabitEthernet0` | SW-Library | `FastEthernet0/2` |
| WLC_Small_Campus | `GigabitEthernet0` | SW-Small-Campus | `FastEthernet0/4` |
| Library_PC | `FastEthernet0` | SW-Library | `FastEthernet0/3` |
| BuildC_IT_Support | `FastEthernet0` | SW-Build-C | `FastEthernet0/7` |
| ISP | `GigabitEthernet0/0` | e-mail server | `FastEthernet0` |
| Liberal_Arts_Faculty | `FastEthernet0` | SW-Bulid-D | `FastEthernet0/2` |
| Liberal_Arts_DeptHeads | `FastEthernet0` | SW-Bulid-D | `FastEthernet0/4` |
| Business_DeptHead | `FastEthernet0` | SW-Build-A | `FastEthernet0/6` |
| Lab_PC_Student | `FastEthernet0` | SW-Build-C | `FastEthernet0/8` |
| BuildA_AP | `GigabitEthernet0` | SW-Build-A | `FastEthernet0/2` |
| BuildD_AP | `GigabitEthernet0` | SW-Bulid-D | `FastEthernet0/5` |

## Services and wireless

The server switch is SW-Build-C. Saved server addresses are DHCP `10.20.60.10`,
AAA `10.20.60.11`, and SysLog `10.20.60.15`. Web Server has no saved IPv4 address.
The email server has `209.165.200.10/24`, but its saved gateway is its own address;
it should use the attached ISP interface `209.165.200.1` for off-subnet traffic.

Main WLC management is `10.20.200.10`; small WLC management is `10.20.205.10`.
Main WLAN mappings: FacultyNet→70, StudentNet→31, StaffNet→80, GuestNet→90.
Small mappings: studentnets→31, facultynets→70, guestnets→0, staffnets→200.
The last two need correction before a successful guest-isolation demonstration.
Five saved laptop addresses are IPv4 link-local (`169.254.0.0/16`), which does not
establish successful DHCP or end-to-end service. Numerical authentication-mode
fields are retained in the JSON but not interpreted as proven authentication.

Full sanitized device/configuration evidence: [project-1.json](../evidence/project-1.json).
No generated diagram is presented as a screenshot of Packet Tracer.
