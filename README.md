# Campus Network — Configuration and Security Review

A Cisco Packet Tracer course-project archive containing a main campus, smaller
campus, ISP and research network. The portfolio revision extracts the actual saved
topology and IOS configurations, reproduces guest-ACL defects with offline tests,
and provides device-specific repair candidates.

**Status:** saved configurations inspected; 12 offline tests passed. Original
`.pkt` files are unchanged. Repair commands are prepared, not applied in Packet
Tracer. No live forwarding, VPN, wireless or convergence test has been executed.

## What is in the project?

| Snapshot | Packet Tracer version | Devices | Stored cables |
| --- | --- | ---: | ---: |
| `Project.pkt` | 8.2.2.0400 | 30 | 25 |
| `Project (1).pkt` | 8.2.2.0400 | 46 | 37 |
| `Project Copy.pkt` | 8.2.2.0400 | 33 | 29 |

`Project (1).pkt` is the current **analysis candidate**, with four routers, eight
switches, five servers, two wireless controllers, four lightweight APs, fifteen
PCs, five laptops and three power devices. Its richer contents do not prove that
it was the final submission. Source identities are in [artifacts.json](artifacts.json).

## Architecture and contributions

Saved configuration demonstrates router-on-a-stick VLAN routing, static routes,
central DHCP relay, RADIUS/SSH management configuration, named IPv4 ACLs, DHCP
snooping, ARP inspection, port-security settings and a site-to-site IPsec design.
Presence of configuration is different from successful operation. The review found
important mistakes alongside those design elements.

See the [actual topology, cable map and addressing](docs/TOPOLOGY.md), and the
[prioritized configuration review](docs/NETWORK_REVIEW.md). This revision adds:

- A read-only, authenticated container extractor using Python and system libgcrypt.
- Sanitized saved-config evidence for all three snapshots; credentials, device
  identifiers, user profiles and command history are excluded from generated output.
- A strict, limited IPv4 ACL model with positive and negative regression cases.
- Four device-specific IOS repair candidates and an exact GUI repair checklist.
- Repeatable evidence and tests in a read-only GitHub Actions workflow.

The original network design predates this revision. Team/member attribution still
needs confirmation; see [provenance](docs/PROVENANCE.md). No license is assigned.

## Confirmed problems and repair status

| Finding in `Project (1).pkt` | Prepared response |
| --- | --- |
| Main guest ACL permits HTTP/HTTPS before its campus deny | Replacement ACL with narrow DHCP/DNS exceptions before campus isolation |
| Small-campus guest interface has no ingress ACL | Explicit guest ACL attachment; faculty ACL attachment also supplied |
| Small staff WLAN uses management VLAN 200; guest WLAN uses VLAN 0 | GUI mapping corrections to staff 80 and guest 90 |
| Legitimate DHCP-server switch port is untrusted under DHCP snooping | Targeted trust setting on SW-Build-C Fa0/3 |
| DHCP advertises a DNS service saved as disabled | DNS enable/record validation checklist |
| Research router has an extra route via mistyped `10.1.20.9` | Remove that exact route, preserving the correct route |

Further findings include management ACL direction, server access-port configuration,
an invalid DHCP pool, address-collision risks, PortFast on inter-switch trunks and
running/startup differences. Read the review before applying any candidate.

## Reproduce the offline review

Requirements: Python 3.12 and system **libgcrypt >= 1.9** with EAX support. No pip
packages, Packet Tracer installation, router image, packet sockets or network
access are required for these commands. Debian/Ubuntu package: `libgcrypt20`.
The current extractor supports this project's modern containers, not every `.pkt`
version or every possible XML schema.

From the repository root:

```bash
python tools/verify_artifacts.py
python tools/inspect_packettracer.py --check
python tools/audit_snapshot.py --check
python -m unittest discover -s tests -v
```

Observed: three source identities match, three evidence files reproduce, static
findings reproduce, and **12 tests pass**. Tests include tampered-container rejection,
credential redaction, original ACL bypass reproduction, candidate allow/deny flows,
implicit deny, rule ordering and rejection of unsupported ACL syntax. See
[validation results](docs/VALIDATION.md) for the exact boundary of these checks.

To regenerate sanitized evidence deliberately, omit `--check` on the extractor and
auditor, inspect the diff for sensitive content, then rerun the checks. The raw
decoded XML is held in memory and is never written by the tool.

## Apply and test in Packet Tracer

Use a disposable copy of `Project (1).pkt` with Packet Tracer 8.2.2 or a compatible
release. Follow [remediation instructions](remediation/README.md), then the
[simulator test plan](docs/VALIDATION_PLAN.md). No script logs into devices or
applies commands automatically. Export sanitized post-change configurations and
save the revised `.pkt` under a new name only after testing. Keep the three
historical originals and update the manifest deliberately for new artifacts.

## Limitations and portfolio value

The ACL model is a small static reasoning tool, not a network emulator. It does
not model routing, L2 forwarding, return traffic, NAT, IPsec, wireless association,
DHCP exchanges or TCP sessions. A modeled permit does not prove reachability.
The prepared fixes have not been accepted by the simulated CLI or saved in `.pkt`.
Management protection and legacy VPN settings still require further repair.

The repository remains private because the unchanged historical `.pkt` files
contain credentials and metadata. Sanitized evidence does not sanitize those
binaries. Its strongest role fit is Network Security / junior security engineering;
feature it only after simulator evidence, publication review and contribution
attribution are complete.
