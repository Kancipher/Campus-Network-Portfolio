# Review architecture and evidence flow

[Project overview](../README.md) · [Network topology](TOPOLOGY.md) · [Demonstration](DEMO.md)

The diagram describes the **offline review tools**, not packet forwarding. The separate topology document maps the saved network, interfaces and addressing.

```mermaid
flowchart TD
    P["Original Packet Tracer snapshots"] --> E["Read-only extractor"]
    E --> S["Sanitized saved evidence"]
    S --> A["Targeted static audit"]
    S --> M["Limited IPv4 ACL model"]
    C["Unapplied repair candidates"] --> M
    T["Regression tests"] --> E
    T --> M
```

| Component | Responsibility and source |
| --- | --- |
| Snapshot identity | [verify_artifacts.py](../tools/verify_artifacts.py) compares sizes/hashes with [artifacts.json](../artifacts.json) |
| Container extraction | [inspect_packettracer.py](../tools/inspect_packettracer.py) authenticates and decodes containers, extracts saved topology/configuration, and redacts supported fields |
| Evidence | [evidence/](../evidence/README.md) contains sanitized saved state for all three snapshots |
| Targeted audit | [audit_snapshot.py](../tools/audit_snapshot.py) identifies specific configuration patterns; it is not a comprehensive scanner |
| Policy reasoning | [acl_model.py](../tools/acl_model.py) evaluates first-match ingress ACL decisions |
| Repair candidates | [remediation/](../remediation/README.md) separates proposed IOS changes and GUI steps from original artifacts |
| Validation | [tests](../tests/test_network_review.py) and the [workflow](../.github/workflows/artifact-checks.yml) check offline invariants |

## Extraction decisions

Python's standard library and ctypes call system libgcrypt for the container's Twofish/EAX format. Authentication, length bounds (10 MB input / 50 MB XML), stream consistency, XML entity-declaration rejection and root/reference checks precede evidence use. Format constants are not user authentication secrets; successful container authentication does not establish authorship or safe network behavior.

Raw XML stays in memory. Generated evidence excludes supported credential fields, device identifiers, user profiles and command history. The historical binaries remain sensitive, and new field types require review before publication.

The three snapshots contain 34 saved IOS running/startup pairs in total. The richer analysis candidate has 12 IOS devices; it is not established as the final submitted design. Detailed saved device and cable relationships are in [TOPOLOGY.md](TOPOLOGY.md).

## ACL model decisions

The model compiles the complete supported rule set before evaluation so unsupported syntax cannot be hidden behind an earlier matching rule. It implements ordered first-match decisions and implicit deny for a limited IPv4 syntax: `ip`, `tcp`, `udp`, `icmp`, `any`, host/wildcard addresses and supported equality port expressions.

It does not model routing, switching, return traffic, NAT, VPN negotiation, wireless association, DHCP exchanges or TCP session state. An unbound ingress ACL can explain a modeled permit but does not prove that a packet reaches its destination. Candidate DNS exceptions do not prove the saved DNS service is enabled.

## Repair and acceptance boundary

Candidates address specific findings in `Project (1).pkt`; they are not a universal campus policy. Same-VLAN traffic can bypass router ACLs, and management access requires an agreed policy before broader changes. The [detailed review](NETWORK_REVIEW.md) preserves unresolved cases and legacy VPN concerns. The [simulator plan](VALIDATION_PLAN.md) remains the acceptance gate for device syntax and actual traffic behavior.
