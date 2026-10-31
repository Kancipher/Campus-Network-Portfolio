# Reproduce the guest ACL example

[Project overview](../README.md) · [Setup](SETUP.md) · [Model architecture](WORKFLOW.md) · [Test evidence](TESTING.md)

This genuine terminal example compares saved ingress policy with the unapplied repair candidates. It reads sanitized saved configurations and local candidate files; it sends no traffic and does not launch Packet Tracer.

From the repository root, with [setup requirements](SETUP.md) satisfied:

```bash
python3 - <<'PY'
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path.cwd() / 'tools'))
from acl_model import Packet, ingress
snapshot = json.loads(Path('evidence/project-1.json').read_text())
devices = {d['name']: d for d in snapshot['devices']}
interface = 'GigabitEthernet0/0.90'
for label, name, source, file in [
    ('Main', 'Router-Gateway-University', '10.20.90.20', 'main-gateway.cfg'),
    ('Small', 'Router-Small-Campus', '10.20.95.20', 'small-campus.cfg'),
]:
    saved = devices[name]['running']
    candidate = (Path('remediation') / file).read_text().splitlines()
    management = Packet(source, '10.20.200.10', 'tcp', 45000, 443)
    before = ingress(saved, interface, management)
    after = ingress(candidate, interface, management)
    assert (before, after) == ('permit', 'deny')
    print(f'{label} guest -> management HTTPS: saved={before}, candidate={after}')
    for target, packet in [
        ('designated DNS UDP', Packet(source, '10.20.60.10', 'udp', 45000, 53)),
        ('external HTTPS', Packet(source, '209.165.200.10', 'tcp', 45000, 443)),
    ]:
        decision = ingress(candidate, interface, packet)
        assert decision == 'permit'
        print(f'{label} guest -> {target}: candidate={decision}')
print('ACL-layer model only; no packet forwarding or simulator test was run.')
PY
```

Observed on 30 October 2026:

```text
Main guest -> management HTTPS: saved=permit, candidate=deny
Main guest -> designated DNS UDP: candidate=permit
Main guest -> external HTTPS: candidate=permit
Small guest -> management HTTPS: saved=permit, candidate=deny
Small guest -> designated DNS UDP: candidate=permit
Small guest -> external HTTPS: candidate=permit
ACL-layer model only; no packet forwarding or simulator test was run.
```

The same output is preserved as [plain text](evidence/presentation-acl-demo.txt). Assertions require both saved guest paths to permit the modeled management HTTPS request and both candidate paths to deny it. Positive DNS/external HTTPS cases help show what the candidate still allows at the ACL layer.

This does not prove DNS availability, routing, forwarding, Wi-Fi, VPN or return traffic. The DNS service is saved disabled, and candidates remain unapplied. See the [configuration findings](NETWORK_REVIEW.md).

## Reproduce the source evidence

```bash
python3 tools/verify_artifacts.py
python3 tools/inspect_packettracer.py --check
python3 tools/audit_snapshot.py --check
```

The 30 October run matched all three source identities and reproduced saved evidence with these counts:

| Snapshot | Devices | Cables | Static observations |
| --- | ---: | ---: | ---: |
| `Project.pkt` | 30 | 25 | 20 |
| `Project (1).pkt` | 46 | 37 | 32 |
| `Project Copy.pkt` | 33 | 29 | 10 |

Static observations can share root causes or indicate a need for investigation. Do not interpret their sum as a count of independent vulnerabilities or simulator failures.

## Simulator demonstration still needed

The [topology](TOPOLOGY.md) is derived from saved data, not a screenshot of an executed simulation. No fictional simulator image is supplied. A future genuine demonstration should show the disposable repaired topology, positive/negative guest and management tests, service availability and sanitized post-change evidence using the [validation plan](VALIDATION_PLAN.md).
