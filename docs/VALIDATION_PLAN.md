# Simulator inspection and validation plan

Every simulator check below is **NOT EXECUTED**. Saved topology/configuration has now been extracted offline; see [TOPOLOGY.md](TOPOLOGY.md) and [NETWORK_REVIEW.md](NETWORK_REVIEW.md). Apply only those relevant to the actual
snapshots; an absent feature is not automatically a defect unless requirements
call for it. Do not save a modified snapshot over the source files.

## Establish the design before testing

For each snapshot record: filename/SHA, Packet Tracer version, compatibility
warnings, device names/models, physical/logical links, interface state, endpoint
addresses, VLAN membership, routing and enabled services. Compare actual contents
rather than names or sizes. Identify the canonical submission with the owner.

For each device, copy relevant CLI output to a local text file, such as
`show running-config`, `show ip interface brief`, `show ip route`,
`show vlan brief`, `show interfaces trunk` and `show access-lists`, where supported
by that simulated device. Inspect secrets before sharing exports. Unsupported
commands must be recorded, not silently treated as passing results.

## Proposed check matrix

| ID | Question | Evidence needed | Acceptance rule | Status |
| --- | --- | --- | --- | --- |
| N01 | Can each file be opened? | Exact app version and warning/output | Opens without unexplained errors | Not executed |
| N02 | Are intended local peers reachable? | Source/destination/interface, ARP and ping/PDU result | Matches recovered requirements | Not executed |
| N03 | Does intended inter-subnet routing work? | Route tables and explicit positive flow | Matches recovered requirements | Not executed |
| N04 | Are prohibited flows denied? | Source/destination/protocol, ACL binding/counters and negative flow | Follows documented trust policy | Not executed |
| N05 | Are VLAN/trunk boundaries correct, if present? | Actual port/VLAN/trunk outputs | Matches recovered topology | Not executed |
| N06 | Do configured DHCP/DNS services work, if present? | Leases, address/gateway/DNS and relevant query | Correct parameters and intended scope | Not executed |
| N07 | Is management restricted? | Management source, protocol and access config | Only policy-authorized management access | Not executed |
| N08 | Do saved settings survive reload/reopen? | Disposable copy and before/after output | Intended config persists | Not executed |
| N09 | Does claimed redundancy work, if present? | Baseline and one-link failure on disposable copy | Meets explicit recovery requirement | Not executed |

Cisco's [Simulation Mode help](https://tutorials.ptnetacad.net/help/default/mode_simulation.htm)
explains Add Simple PDU, Auto Capture/Play and Capture/Forward. Use PDU/event details
when supported to inspect where a packet stops. A green link or successful ping
alone cannot prove ACL correctness for other ports or flows.

For each observed test retain: date, snapshot SHA, app version, topology/config
revision, expected result established beforehand, actual result, screenshot/log
path and limitations. Keep failures and ambiguous results. Do not create synthetic
“passed” rows. The extracted topology diagram reflects stored cables, not simulator execution.
