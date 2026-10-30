# Campus Network — Saved Configuration Review

Review Cisco Packet Tracer campus-network snapshots with Python configuration audits, reproducible ACL findings, and device-specific repair candidates.

A main campus, smaller campus, ISP and research network form the original course project. The later review turns its saved topology and IOS configurations into inspectable evidence, then tests specific access-control mistakes offline.

**Evidence boundary:** saved configurations inspected; 12 offline tests passed on 30 October 2026. Original `.pkt` files are unchanged. Repair candidates are **unapplied**. Packet forwarding, wireless, VPN and simulator acceptance remain untested.

[ACL demonstration](docs/DEMO.md) · [Quick start](#quick-start) · [Network topology](docs/TOPOLOGY.md) · [Review workflow](docs/WORKFLOW.md) · [Detailed findings](docs/NETWORK_REVIEW.md) · [Test evidence](docs/TESTING.md)

## Engineering highlights

- Extract three authenticated Packet Tracer containers read-only, with bounded decoding and explicit format checks.
- Inspect saved device configurations through sanitized evidence, with scoped redaction of credentials and identifying metadata.
- Reproduce a guest-to-management ACL bypass and evaluate candidate policies across **44 guest-flow cases** in the test suite.
- Trace findings to individual interfaces, ACL bindings, DHCP settings, WLAN mappings and running/startup differences.
- Keep targeted IOS repair candidates separate from historical artifacts and from the unexecuted simulator validation plan.

## Demonstration: guest access control

The offline model evaluates the saved ACL and proposed replacement. This is actual output from the [reproducible example](docs/DEMO.md):

```text
Main guest -> management HTTPS: saved=permit, candidate=deny
Main guest -> designated DNS UDP: candidate=permit
Main guest -> external HTTPS: candidate=permit
Small guest -> management HTTPS: saved=permit, candidate=deny
Small guest -> designated DNS UDP: candidate=permit
Small guest -> external HTTPS: candidate=permit
ACL-layer model only; no packet forwarding or simulator test was run.
```

A modeled permit is an ACL decision, not proof of reachability. The model does not simulate routing, switching, return traffic or service availability.

## Network and technology

The saved design includes router-on-a-stick VLAN routing, static routes, DHCP relay, RADIUS/SSH management configuration, IPv4 ACLs, DHCP snooping, ARP inspection, port-security settings and a site-to-site IPsec design. Configuration presence does not establish successful enforcement; the review found important mistakes.

| Snapshot | Saved version | Devices | Cables |
| --- | --- | ---: | ---: |
| `Project.pkt` | 8.2.2.0400 | 30 | 25 |
| `Project (1).pkt` | 8.2.2.0400 | 46 | 37 |
| `Project Copy.pkt` | 8.2.2.0400 | 33 | 29 |

`Project (1).pkt` is the **analysis candidate**, not a confirmed final submission. It contains four routers, eight switches, five servers, two wireless controllers and four lightweight APs, alongside clients and power devices. See the [saved topology and addressing](docs/TOPOLOGY.md).

| Technology | Role |
| --- | --- |
| Cisco Packet Tracer / IOS configuration | Original network snapshots and device-specific repair candidates |
| Python 3.12 / system libgcrypt | Read-only extraction, static audit and limited IPv4 ACL model; no pip dependencies |
| unittest / GitHub Actions | Artifact, extraction, redaction, model and regression checks |

## Quick start

Use Python 3.12 and system **libgcrypt >= 1.9** with EAX support (`libgcrypt20` on Debian/Ubuntu). From the repository root:

```bash
python3 tools/verify_artifacts.py
python3 tools/inspect_packettracer.py --check
python3 tools/audit_snapshot.py --check
python3 -m unittest discover -s tests -v
```

These commands require no Packet Tracer installation or network access. On 30 October 2026, all three artifact identities matched, extraction and audit evidence reproduced, and **12 tests passed**, including 44 candidate guest-flow cases. [Setup and regeneration](docs/SETUP.md) explains requirements; [testing](docs/TESTING.md) records the evidence and limits.

## Findings and repair status

| Saved configuration finding | Prepared response |
| --- | --- |
| Main guest ACL permits web traffic before the campus deny | Narrow DHCP/DNS exceptions followed by campus isolation |
| Small-campus guest interface lacks an ingress ACL | Explicit guest and faculty ACL attachments |
| Small staff/guest WLANs map to management VLAN 200 / VLAN 0 | GUI mapping checklist for staff 80 / guest 90 |
| Legitimate DHCP-server switch port is untrusted | Targeted SW-Build-C Fa0/3 trust candidate |
| Advertised DNS service is saved disabled | Service and record validation checklist |
| Research router includes a mistyped extra next hop | Remove that exact route while retaining the correct route |

The [configuration review](docs/NETWORK_REVIEW.md) also covers management ACL direction, DHCP pool/address risks, server-port inconsistencies, PortFast and startup drift. Static observations can overlap and are not independent vulnerability counts.

Candidates in [remediation/](remediation/README.md) target a **disposable copy** of `Project (1).pkt`. They have not been accepted by the simulated CLI or saved into a revised snapshot. Follow the [simulator validation plan](docs/VALIDATION_PLAN.md) before claiming a working repair. Management protection and legacy VPN settings require further work.

## Provenance and limitations

The original team design predates the later AI-assisted extraction, review, tests and repair support. Individual contribution attribution remains unconfirmed; [provenance](docs/PROVENANCE.md) preserves the import history and upstream uncertainty. No license is assigned.

The original private `.pkt` files still contain historical credentials and metadata. Generated redaction does not sanitize those binaries or guarantee removal of every possible sensitive field. Keep publication and attribution review separate from test success.

This project supports **Network Security and junior security engineering** through configuration analysis, segmentation reasoning and regression testing. It is a secondary portfolio candidate until simulator evidence and publication review are complete.
