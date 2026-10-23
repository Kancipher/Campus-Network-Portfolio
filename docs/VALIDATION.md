# Validation record — October 23, 2026

Environment: Linux container, Python 3.12, system libgcrypt. Packet Tracer is not
installed and native app access is unavailable. An independent read-only decoder
now makes saved topology/configuration inspectable; the earlier integrity-only
review is superseded for static inspection.

| Executed check | Result |
| --- | --- |
| `python tools/verify_artifacts.py` | All 3 originals match size/SHA-256 |
| `python tools/inspect_packettracer.py --check` | All 3 authenticated extractions reproduce committed sanitized evidence |
| `python tools/audit_snapshot.py --check` | Static findings reproduce |
| `python -m unittest discover -s tests -v` | 12 tests passed, including 44 guest-candidate flow cases |
| `python -m compileall -q tools tests` | Passed |
| One-byte container corruption | EAX authentication rejects it in the suite |
| Initial integrity altered/missing/unexpected probes | Rejected, exit 1 |

Extraction: Project=30 devices/25 cables, Project (1)=46/37, Project Copy=33/29.
All record version 8.2.2.0400. Generated output contains 34 IOS running/startup
pairs across all snapshots, not raw XML, profiles, history or credential values.
Redaction tests use synthetic secrets. Actual IOS credential-token comparison is
performed privately before upload; redaction is scoped to observed families, not
a universal guarantee for arbitrary future files.

The ACL suite reproduces original guest-layer permits and tests proposed denies
for private HTTP/HTTPS/SNMP/non-designated DNS, plus DHCP/designated DNS/external
positives. It also checks ordering, implicit deny, wildcard/host/source-port
matching, unsupported syntax and missing bindings. A permit means only that the
modeled ACL layer does not drop that packet. No routing, service, TCP session,
NAT, VPN, wireless, DHCP exchange, convergence or same-VLAN isolation is simulated.

The first hosted integrity workflow passed in PR #1 and was subsequently merged
by the owner. The follow-up workflow additionally regenerates evidence and runs
these tests. Its current hosted result is recorded in the follow-up PR; do not
interpret the earlier integrity success as a network-test result.

No `.pkt` was rewritten. The four IOS repair files are candidates for a disposable
simulator copy; no CLI acceptance, packet forwarding or reboot result is claimed.
