# Code-level checks

Some controls can be confirmed in the code that builds them. The `secscan` skill holds that knowledge, in `skills/analysis/secscan/references/`. This skill points to it by file name and copies none of it.

## Which reference confirms which kind of control

| Kind of control in the architecture | `secscan` reference to cite in "Verified by" |
|---|---|
| Authentication and authorisation on every route | `auth-gaps.md` |
| Secrets kept out of code and configuration | `secrets-patterns.md` |
| Encryption in transit | `transport.md` |
| Cryptography choices for encryption at rest, hashing and signing | `weak-crypto.md` |
| Logs that hold no secrets or restricted data | `logging-hygiene.md` |
| Queries built without injection | `sql-injection.md` |
| Commands built without injection | `command-injection.md` |
| Known vulnerable dependencies | `dep-audit.md` |
| Build pipeline and supply chain | `ci-supply-chain.md` |
| Hardened container images | `container-hardening.md` |

## How to use it

- In a control's "Verified by" field, name the reference file beside the requirement's own verification method, for example "test, and a `secscan` check to `auth-gaps.md`".
- A finding from a `secscan` report in the inputs is evidence about a control, never a new threat. A finding that suggests a threat the model does not hold goes to the risk manager.
- Running `secscan` over code is not part of this skill. When code exists and the brief asks for it, name it in the hand-offs.
