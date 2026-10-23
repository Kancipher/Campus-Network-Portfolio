# Technical and recruiter review

## Prioritized findings

1. **Confirmed evidence/reproducibility gap:** only three binary snapshots exist;
   no report, README, requirements, version or runtime results were supplied.
2. **Confirmed ambiguity:** all three files have different hashes, but neither
   their ordering nor which is the canonical final design can be established.
3. **Review blocker:** Packet Tracer is unavailable, so architecture, credentials,
   authentication, ACLs, routing and services cannot be inspected or repaired.
   This is a limitation, not a confirmed insecure configuration.
4. **Authorship/licensing uncertainty:** the original team and rights are not
   recorded in the archive. A standalone copy must retain this qualification.

Implemented improvements: actual inventory/manifest; integrity tool and observed
negative checks; truthful README and reproduction boundary; proposed read-only CI;
provenance notes and a concrete simulator validation matrix. All three `.pkt` files
are preserved unchanged. No network feature was added or claimed.

## Recruiter scores

Scores are subjective, out of 5. N/A means not assessable; it does not mean zero.
After scores describe the locally prepared revision.

| Dimension | Before | After | Evidence boundary |
| --- | ---: | ---: | --- |
| Technical quality | N/A | N/A | Cannot inspect embedded design |
| Security | N/A | N/A | No credential/configuration review |
| Reproducibility | 1 | 2 | File identities and opening procedure; app version unknown |
| Testing | 1 | 2 | Integrity/negative checks; no network tests |
| Documentation | 0 | 3 | Clear inventory and next validation steps; topology missing |
| Career relevance | 2 provisional | 2 provisional | Potential Network Security relevance, implementation unknown |

Do not assign an overall engineering score or rank an unseen topology as secure.
Do not feature it yet. Potential category: Network Security / junior network
engineering, subject to simulator evidence. Defensive Security, Cloud Security/IAM,
DevSecOps/AppSec and GRC competencies are not demonstrated by file names alone.

Suggested description: “Campus-network Packet Tracer snapshots with provenance,
artifact verification and an explicit simulator validation plan.”
Suggested topics: packet-tracer, network-simulation, networking, student-project.
The description and topics are used for the standalone private portfolio copy;
the original fork is untouched.

Future work: recover team/contribution records; inspect all snapshots; choose the canonical
version; obtain actual topology/config exports and test evidence; fix demonstrated
faults on a branch; then evaluate security-role value. No license is assigned;
resolve contributor rights before recommending a particular license.
