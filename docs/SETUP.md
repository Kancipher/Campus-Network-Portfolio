# Setup and safe reproduction

[Project overview](../README.md) · [Demo](DEMO.md) · [Test evidence](TESTING.md)

## Offline review

Use Python 3.12 and system libgcrypt >= 1.9 with EAX support. The 30 October 2026 run used Python 3.12.14 and libgcrypt 1.10.3 on Linux. Debian/Ubuntu provides libgcrypt through `libgcrypt20`; the project has no pip dependencies. No router image, packet sockets, radio, Packet Tracer installation or network access is required.

Run from the repository root:

```bash
python3 tools/verify_artifacts.py
python3 tools/inspect_packettracer.py --check
python3 tools/audit_snapshot.py --check
python3 -m unittest discover -s tests -v
python3 -m compileall -q tools tests
```

The first command checks snapshot identities, the next two compare regenerated sanitized evidence with committed JSON, and unittest checks extraction and the limited ACL model. None proves end-to-end network operation. See [TESTING.md](TESTING.md).

The extractor targets the modern container format present in these three files, not every Packet Tracer version or XML schema. A missing/unsupported libgcrypt installation prevents decoding; preserve the authenticated-container checks rather than bypassing them.

## Deliberate evidence regeneration

Omitting `--check` from the extractor or auditor writes generated JSON. Do this on a review branch, inspect the diff for correctness and sensitive content, then rerun the commands above. The extractor holds decoded XML in memory and does not write raw XML. Its redaction is scoped, not a universal sanitization guarantee.

Original identities are recorded in [artifacts.json](../artifacts.json). Keep historical snapshots unchanged; add any genuinely new artifact deliberately with its own provenance and identity.

## Packet Tracer validation

Use Packet Tracer 8.2.2 or a compatible release with a disposable copy of `Project (1).pkt`. Read the [configuration review](NETWORK_REVIEW.md), [repair instructions](../remediation/README.md) and [validation plan](VALIDATION_PLAN.md) together. Confirm candidate ACL names are unused and inspect device/interface names before entering commands.

No repository script logs into devices, applies configuration or saves startup configuration. Candidate commands remain unapplied. Record both allowed and denied traffic, service availability, wireless association and relevant VPN behavior before saving a revised snapshot under a new name. Simulator acceptance and post-change behavior have not been tested in this environment.
