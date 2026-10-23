# Local verification — October 23, 2026

Linux container, Python 3.12. No Packet Tracer installation/native application
access. The three files were inventoried, byte-sized and SHA-256 hashed. Their
binary contents were not decoded into topology/configuration. All three hashes
differ, which establishes different byte content, not different functioning designs.

| Executed check | Result |
| --- | --- |
| `python tools/verify_artifacts.py` | All 3 match supplied bytes |
| Alter one byte in disposable `Project.pkt` copy | Rejected, exit 1 |
| Remove `Project.pkt` from disposable copy | Rejected, exit 1 |
| Add unexpected `.pkt` to disposable copy | Rejected, exit 1 |

These are artifact integrity checks. They are not routing, security, simulator
compatibility or device configuration tests. The initial hosted push and pull-request checks passed after import on October 23,
2026: https://github.com/Kancipher/Campus-Network-Portfolio/pull/1 .
Those hosted checks also verify identities/compilation only. No network configuration was changed and no `.pkt` was rewritten.
