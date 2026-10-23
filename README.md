# Campus Network — Packet Tracer Project Archive

Three Cisco Packet Tracer network snapshots preserved from a supplied course-project
archive. This revision adds clear artifact identities, a reproducible integrity
check, and an inspection plan so the design can be reviewed without guessing which
file is authoritative.

**Verification status:** the three files are distinct and match their recorded
SHA-256 hashes. Their topology and embedded configurations have not been opened in
Packet Tracer during this review. Routing, VLANs, ACLs, DHCP, redundancy and security
controls are therefore **unverified**, rather than advertised as implemented.

## Supplied artifacts

| File | Bytes | Status |
| --- | ---: | --- |
| `Project.pkt` | 148,736 | Preserved unchanged; purpose/version unknown |
| `Project (1).pkt` | 202,124 | Preserved unchanged; purpose/version unknown |
| `Project Copy.pkt` | 138,107 | Preserved unchanged; purpose/version unknown |

The archive contains no README, report, topology image, device configuration
exports, license or Git history. File names and byte sizes cannot establish which
snapshot is latest, complete, correct or best. No file was renamed or chosen as a
canonical final submission.

## Purpose and technologies

The supplied project name identifies a campus-network simulation. Cisco Packet
Tracer is the simulation format/tool; Python 3.12 is used only by the added
artifact checker, and GitHub Actions can repeat that check. No Python code builds
or configures the simulated network. Device models, network requirements,
addressing plan and component interactions still need to be recovered from the
snapshots. A topology diagram will be added only after it can match the actual file.

## Inspect the project

1. Obtain Packet Tracer through [Cisco Networking Academy](https://www.netacad.com/learning-collections/cisco-packet-tracer).
2. Work on a copy of each snapshot; leave the original three files unchanged.
3. Open each `.pkt` through **File → Open**. Record your Packet Tracer version and
   any compatibility warning; the original required version is unknown.
4. Inspect the Logical workspace and each device's configuration/CLI. Save a genuine
   topology screenshot and sanitized configuration exports before making changes.
5. Establish the intended reachability policy, then perform the checks in
   [VALIDATION_PLAN.md](docs/VALIDATION_PLAN.md). Record both permitted and prohibited
   flows; successful ping alone does not establish segmentation or security.

Packet Tracer is not installed in the current environment, and native app access
is unavailable. No simulator result, screenshot or device configuration is fabricated.

## Verify file identity

From the repository root, using Python 3.12; no third-party package is required:

```bash
python tools/verify_artifacts.py
```

Observed output:

```text
PASS: 3 snapshot identities match. Packet Tracer behavior remains unverified.
```

The checker compares byte sizes/SHA-256 hashes, rejects missing/changed snapshots
and reports unexpected root-level `.pkt` files. It also rejects symlinks and unsafe
or duplicate manifest filenames. [artifacts.json](artifacts.json) records the exact
baseline. A matching hash does not mean a file is valid or its network is correct.
If you deliberately revise a snapshot, retain the original, name the new version
clearly, and review an updated manifest with the corresponding configuration diff.

## Security review boundary

Binary `.pkt` files may contain device credentials, addresses or personal metadata.
They have not been decoded or credential-audited here. Keep a new imported
repository private until its content and publication rights have been checked.
Do not publish passwords, SNMP communities or private keys in configuration exports.

A future audit should inspect management access, SSH/Telnet settings, account and
privilege configuration, ACL direction/order, VLAN/trunk boundaries, routing,
unnecessary services and configuration persistence. These are review topics, not
claims about what the supplied files implement. No claim of cloud security, IAM,
incident-response automation or compliance is supported by the current evidence.

## Development and collaboration

The proposed [workflow](.github/workflows/artifact-checks.yml) checks artifact
identity and Python compilation. A hosted run has not been observed; it does not
launch Packet Tracer or test network connectivity. See [verification record](docs/VALIDATION.md)
for local positive and negative checks.

Preserve all three original snapshots. Add evidence for the selected version,
explain changes in a dedicated branch, and review any manifest changes. Configuration
exports and simulator observations are more useful than an invented generic campus
diagram. [PROVENANCE.md](docs/PROVENANCE.md) describes the source/attribution limits.
No license was supplied or assigned.

## Highest-value next work

Recover the author/team, individual contributions and course requirements, open all three files, select the
canonical design based on observed contents, export sanitized per-device configs,
and capture topology plus positive/negative flow tests. Only then repair confirmed
configuration defects. Until that work is complete, this is a secondary portfolio
artifact rather than a featured cybersecurity project.
