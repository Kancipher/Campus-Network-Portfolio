# Verification record — 30 October 2026

[Project overview](../README.md) · [Setup](SETUP.md) · [Reproducible ACL example](DEMO.md)

This presentation pass re-executed the existing offline checks against main commit `096d8507a1ce87d51ed25c1a10ff6d14cabaa010`. Environment: Linux, Python 3.12.14, system libgcrypt 1.10.3. No application, model, workflow, candidate or original snapshot was changed by the presentation pass.

The three original `.pkt` files were recovered from the preserved import ZIP and each size/SHA-256 matched the repository manifest before inspection. Locally transported generated JSON needed its canonical final newline restored; content otherwise matched. This was a source-transfer detail, not a repository defect or remote evidence change.

## Executed checks

| Command / example | Observed result | Evidence boundary |
| --- | --- | --- |
| `python3 tools/verify_artifacts.py` | PASS: three identities match | File identity only |
| `python3 tools/inspect_packettracer.py --check` | PASS: all three snapshots reproduce (30/46/33 devices; 25/37/29 cables) | Saved topology/configuration extraction |
| `python3 tools/audit_snapshot.py --check` | PASS: existing findings reproduce (20/32/10 observations) | Targeted static checks; not simulator failures |
| `python3 -m unittest discover -s tests -v` | 12 test methods passed, including 44 candidate guest-flow cases | Supported extractor/model behavior |
| `python3 -m compileall -q tools tests` | Exit 0 | Python syntax compilation |
| [Documented ACL demonstration](DEMO.md) | Saved permit / candidate deny for management HTTPS on both campuses; positive DNS/external HTTPS cases permit | ACL-layer reasoning only |

The suite covers authenticated extraction, tamper/short-container rejection, scoped redaction, original guest bypass reproduction, candidate permit/deny cases, faculty binding, first-match/implicit-deny behavior, wildcard/host/source-port handling, missing bindings, unsupported syntax rejection and selected static findings. It is not 44 independent unit-test methods.

## Historical and hosted evidence

[VALIDATION.md](VALIDATION.md) preserves the earlier technical verification record. [VALIDATION_PLAN.md](VALIDATION_PLAN.md) separates unexecuted simulator cases. The configuration review supersedes the earlier integrity-only limitation: saved routers/switches and policies can now be inspected, while runtime behavior remains unproven.

The existing [GitHub Actions workflow](../.github/workflows/artifact-checks.yml) repeats offline checks. The pull request's Checks panel is the authoritative hosted status for the presentation branch; a historical passing run does not establish a current passing run or network security.

## What has not been verified

Packet Tracer GUI execution, IOS candidate acceptance, post-change snapshots, packet forwarding, wireless association, DHCP/DNS service behavior, VPN negotiation, convergence, hardware and production deployment remain untested. Management-policy gaps and legacy VPN settings remain unresolved. The ACL model has the explicit scope described in [WORKFLOW.md](WORKFLOW.md).

Original snapshots retain historical credentials and metadata; test success does not make them safe to publish. No raw XML or secret values are included in the demonstration.
