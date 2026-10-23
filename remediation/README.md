# Candidate repairs — not yet applied in Packet Tracer

These commands target **only `Project (1).pkt`** with the identity in `artifacts.json`.
Keep the original unchanged. Open a disposable copy in Packet Tracer 8.2.2 or a
compatible release, record warnings, and use each named device's console. Inspect
existing config first. `PORTFOLIO_GUEST_IN` must not already exist: the files create
a new ACL before attaching it, without deleting the historical ACLs.

| File | Device | Change |
| --- | --- | --- |
| [main-gateway.cfg](main-gateway.cfg) | Router-Gateway-University | Ordered guest ACL and ingress binding on `.90` |
| [small-campus.cfg](small-campus.cfg) | Router-Small-Campus | Same guest policy and missing faculty `.70` binding |
| [building-c.cfg](building-c.cfg) | SW-Build-C | Trust legitimate DHCP server port, proposed web access VLAN, remove uplink PortFast |
| [research-router.cfg](research-router.cfg) | Research Facility | Remove one mistyped static route |

The building-C web port change is conditional on confirming Web Server belongs in
VLAN 60. Do not paste commands into a different snapshot or device. CLI acceptance,
runtime effects and persistence remain unverified. Use the disposable copy as the
rollback: close without saving if an unexpected result occurs. No commands write
startup configuration automatically. After successful tests, explicitly save the
chosen state and a new `.pkt` filename.

## GUI and remaining configuration changes

1. **Small WLC:** change `guestnets` VLAN 0→90 and `staffnets` 200→80. Preserve
   management VLAN 200. Verify interfaces, DHCP, controller discovery and the
   switch port/tagging configuration; correct mapping alone does not prove Wi-Fi works.
2. **DHCP-Server:** disable/remove the malformed default `serverPool` after verifying
   it is unused; preserve the named role pools. Exclude/reserve static WLC addresses
   `.200.10` and `.205.10` (for example start management ranges at `.20`, preserving
   end within `.209`/`.204`). Check all static devices before choosing a range.
3. **DNS:** enable the intended service at `10.20.60.10` and add only the actual lab
   records. Test direct UDP and TCP queries and DHCP-provided resolver settings.
4. **Email server:** set gateway to attached ISP `209.165.200.1`. **Web Server:**
   choose an unused server-VLAN address and gateway `10.20.60.1`; verify service.
5. **Inter-switch trunks:** remove `spanning-tree portfast trunk` from Building A/B/C
   Fa0/1 and main-core Fa0/2, Fa0/3, Fa0/4. Building-C Fa0/1 is in its candidate file.
   Do not apply BPDU Guard to inter-switch links as a substitute.
6. **Management:** design destination-side filtering for both `.200/24` and
   `.205/24`, preserving approved network-admin access and infrastructure responses.
   Confirm which hosts may manage which devices. Router ACLs cannot isolate clients
   already placed in the same management VLAN.
7. Compare running/startup configurations, validate intended port roles, test
   port-security and save only the reviewed passing configuration.

## Minimum acceptance tests

For each campus test guest→both management networks on TCP/80, TCP/443 and UDP/161
**denied**; guest→AAA/private hosts **denied**; guest→designated DNS on UDP/TCP53
and DHCP **allowed**; intended external traffic **allowed**. Check ACL hit counters
and the actual packet path. Include faculty/staff authorization and management
positives so a blanket outage cannot masquerade as a security pass.

Capture DHCP lease details, non-link-local Wi-Fi addresses, DNS answers, correct
default gateways, route tables and both sides of any VPN before claiming success.
Use [the simulator matrix](../docs/VALIDATION_PLAN.md) for evidence recording.
