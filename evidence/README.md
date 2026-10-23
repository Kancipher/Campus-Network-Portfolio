# Sanitized saved-configuration evidence

`project.json`, `project-1.json` and `project-copy.json` are deterministic extracts
from the three unchanged `.pkt` files. Regenerate/check with
`python tools/inspect_packettracer.py [--check]`. `static-findings.json` is produced
by `python tools/audit_snapshot.py [--check]`.

The exports contain selected topology fields and redacted IOS running/startup
lines. They omit raw XML, user profiles, command logs, credential-bearing IOS
lines, serials and observed sticky MAC identifiers. The extractor is scoped to
this archive's schema and observed credential families; inspect future diffs.
The historical `.pkt` binaries still contain credentials and metadata and remain
private. A valid container tag and saved config do not prove network operation.

`project-1.json` is the analysis candidate, not an asserted final submission.
Observations are not all independent vulnerabilities and do not represent live
simulator failures. See [the review](../docs/NETWORK_REVIEW.md).
