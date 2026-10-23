# Technical and recruiter review

The initial review preserved three opaque snapshots and added integrity checks.
The follow-up now decodes actual saved topology/configuration from all three and
provides a reproducible static review. See [NETWORK_REVIEW.md](NETWORK_REVIEW.md)
for prioritized defects and evidence, [TOPOLOGY.md](TOPOLOGY.md) for the actual
architecture, and [VALIDATION.md](VALIDATION.md) for executed checks.

## Before and current assessment

Subjective scores out of 5. A newly assessable insecure configuration is not a
security improvement merely because it is documented. Proposed fixes are not
applied in the source snapshots.

| Dimension | Initial source | Current revision | Evidence boundary |
| --- | ---: | ---: | --- |
| Technical quality | Initially unassessable | 3 | Segmented campus design with concrete configuration defects |
| Security | Initially unassessable | 2 | Guest/management/WLAN/DHCP issues remain in historical binaries |
| Reproducibility | 1 | 3 | Version, topology and sanitized config extraction; no simulator run |
| Testing | 1 | 3 | 12 offline tests / 44 candidate guest cases; no live forwarding |
| Documentation | 0 | 4 | Real architecture, addressing, findings, repair candidates and evidence |
| Career relevance | 2 provisional | 3 | Demonstrable network configuration review and regression reasoning |

The best fit is Network Security or junior Security Engineering. The review also
supports defensive troubleshooting, but this is not a SOC detection platform,
cloud IAM project or compliance implementation. Keep it secondary until a revised
simulation passes positive and negative flow tests and authorship is documented.

## Truthful resume candidates

Use after understanding and adopting the AI-assisted review; do not claim sole
original design or a successful deployment.

- Inspected three Packet Tracer snapshots by extracting saved topology and sanitized
  configurations, documenting a 46-device campus design and concrete ACL, WLAN and
  DHCP configuration defects.
- Built a limited IPv4 ACL regression model and 12 offline tests, including 44
  allow/deny cases for proposed guest segmentation repairs.
- Prepared device-specific IOS remediation candidates and a simulator validation
  matrix while preserving original snapshots and documenting untested behavior.

## Interview explanation

“The course archive models main and small campuses connected through static
routing, with a separate ISP and research network. I added a read-only extraction
workflow so the saved configurations could be reviewed as text. That exposed a
guest ACL ordering mistake, a missing guest ACL binding, management VLAN placement
and DHCP/DNS inconsistencies. I prepared focused repair candidates and tested the
ACL logic offline. The challenging part was distinguishing a saved setting from
proof that a network works. I still need to load a disposable copy in Packet
Tracer, apply the reviewed changes, and collect both allowed and blocked traffic
results. Original team contributions remain separately attributed.”

Next: confirm final snapshot/team roles; apply and validate the candidates; complete
management policy; repair WLC/DHCP/DNS GUI settings; capture genuine simulator
results; modernize VPN choices where supported. No license is assigned.
