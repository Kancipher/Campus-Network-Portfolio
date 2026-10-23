# Saved-configuration security review — October 23, 2026

## Evidence and scope

All three containers were authenticated with Twofish-EAX, decoded, length-checked
and parsed as XML. Saved version: 8.2.2.0400. The earlier integrity-only review
could not inspect the design; this follow-up supersedes that limitation for static
configuration analysis. Packet Tracer still has not run here.

The detailed review uses `Project (1).pkt` (46 devices / 37 cables), without
declaring it the final submission. [Sanitized evidence](../evidence/project-1.json)
contains 12 router/switch running and startup configs, VLAN databases, cable
endpoints, selected server fields and WLAN mappings. The other snapshots contain
11 IOS devices each. [Machine-readable observations](../evidence/static-findings.json)
are reproducible. Their row count is not a count of independent vulnerabilities:
one root problem can produce several observations, and some are investigation cues.

## Highest-priority findings

1. **Guest policy bypass at the ACL layer.** Main `GUEST_OUT` permits TCP/80 and
   TCP/443 to any destination before denying `10.20.0.0/16`. A guest packet to
   `10.20.200.10:443` matches the permit first. Small router `Gi0/0.90` has no
   ingress ACL at all, despite a `GUEST_OUT` definition. The new model reproduces
   both permits. This does not claim an actual HTTPS service was reachable.
   Candidate: the two gateway files under `remediation/` create and bind a new ACL,
   retaining DHCP/designated DNS exceptions and external traffic.
2. **Wireless trust-zone mismatch.** Small WLC `staffnets` maps to VLAN 200
   (management), and `guestnets` maps to VLAN 0 rather than guest VLAN 90. Enabled
   saved WLAN entries establish the mismatch. Actual client association is untested.
   Change staff→80 and guest→90 in the GUI; keep management on 200. Small faculty
   router subinterface `.70` also lacks its role ACL; a binding candidate is supplied.
3. **Management protection is incomplete.** `MGMT_PROTECT` is applied inbound on
   management subinterfaces: this filters packets arriving *from* management, not
   packets leaving other VLANs *toward* management. Main role ACLs deny main
   management `/24` but not small-campus `10.20.205.0/24`; the small management ACL
   also has no general deny for its own `.205` destination. Same-VLAN traffic never
   traverses a router ACL. A complete fix needs an agreed management policy and
   service-return exceptions (RADIUS, DHCP, DNS and controller/AP control traffic),
   not blindly reversing an ACL. No generic management rewrite was applied.
4. **DHCP snooping trust mismatch.** Cable evidence connects SW-Build-C Fa0/3 to
   DHCP-Server. Snooping is enabled for VLAN 60, but that port lacks trust. Server
   replies on an untrusted L2 port are normally rejected. A targeted trust candidate
   is supplied; actual leases must be retested. Do not trust client ports broadly.
5. **DNS and DHCP service inconsistencies.** Active DHCP pools advertise
   `10.20.60.10` for DNS, while its DNS service is saved as disabled. Its enabled
   default `serverPool` starts at network address `10.20.60.0`, extends outside
   `/24` to `10.20.61.255`, and supplies gateway/DNS `0.0.0.0`. Management pools
   include the static WLC addresses `.200.10` and `.205.10`; confirm reservations
   or move dynamic ranges. Five saved laptops have link-local IPv4 addresses.
   These observations support unfinished address/service configuration, not one
   uniquely proven cause of wireless failure.

## Other defects and hardening work

- Research router has both a correct next hop `10.20.1.9` and a typo `10.1.20.9`
  for `10.20.1.4/30`. Remove only the typo. Recursive resolution/runtime routing
  was not tested; the correct sibling route means this is not proof of total outage.
- Web Server is cabled to SW-Build-C Fa0/2, configured as a trunk with no server
  VLAN 60 in its allow list. The server has no saved IPv4 address. Candidate access
  VLAN 60 requires confirming the intended web-server role/address first.
- Email server `209.165.200.10/24` uses itself as its gateway, rather than ISP
  `209.165.200.1`. This is inconsistent for off-subnet traffic; GUI correction listed.
- Six endpoints of the three main-campus inter-switch trunks have PortFast trunk
  enabled. Remove PortFast from switch-to-switch ports; keep edge behavior separate.
- Six IOS devices in the candidate have different running/startup configs.
  Differences establish persistence risk, not an observed reload failure. Inspect
  `show` output and save the selected verified state after tests.
- Building A labels and access VLANs do not consistently match their apparent
  roles: the Administration and Business Faculty endpoints are on VLAN 10. Determine
  intended roles before reassigning them; if faculty moves to VLAN 20, its uplink
  allow list must also carry 20. Do not change VLANs from labels alone.
- Several port-security subcommands appear without `switchport port-security`
  enablement; user-facing ports also lack consistent explicit access mode. Confirm
  behavior with `show port-security interface` before claiming enforcement.
- Existing credentials, RADIUS shared keys, SNMP communities and VPN pre-shared keys
  are embedded in the historical source. Generated JSON removes these IOS lines;
  the original binaries are still credential-bearing. No credential values are
  included here. Research/ISP and switch management hardening is incomplete.
- IPsec configuration uses legacy IKEv1/group 5 and PFS group 2 with SHA-1-era
  transforms. Treat it as a historical simulation design, not a production VPN
  recommendation or proof of successful negotiation.

## Static tests versus operation

The two guest candidate ACLs have 44 positive/negative modeled cases in total.
They block internal HTTP, HTTPS, SNMP and non-designated DNS destinations while
allowing DHCP, designated UDP/TCP DNS and the external example server. The model
understands only the explicitly documented IPv4 syntax and rejects unsupported
rules. It does not decide end-to-end reachability or service availability.
No fix is saved in a revised `.pkt`; no simulator result is fabricated.

## References and extraction provenance

- [Cisco IOS ACL ordering and direction](https://www.cisco.com/en/US/docs/ios-xml/ios/sec_data_acl/configuration/15-1mt/IP_Access_List_Overview.html)
- [Cisco DHCP snooping and server-port trust](https://www.cisco.com/c/en/us/support/docs/switches/catalyst-9600-series-switches/226185-understanding-dhcp-snooping-for-packets.html)
- [Cisco PortFast guidance](https://www.cisco.com/c/en/us/support/docs/lan-switching/spanning-tree-protocol/69980-errdisable-recovery.html)
- [mircodz/pka2xml format reference](https://github.com/mircodz/pka2xml/blob/master/include/pka2xml.hpp), inspected blob `da9184c3d956f5ad02400bb0294278c012794d6e`.
- [libgcrypt cipher API](https://gnupg.org/documentation/manuals/gcrypt/Working-with-cipher-handles.html)

The extractor independently implements only the read path against libgcrypt; it
does not download or run third-party converters, patch Packet Tracer, alter scoring,
bypass login or write a simulation container. A valid format tag is not proof of
authorship or protection of embedded credentials.
