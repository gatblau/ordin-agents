# Control effectiveness and the evidence for residual risk

A control lowers a risk only when it is designed to address the cause or consequence, and it actually operates as designed. The two are judged separately.

## Design effectiveness

Does the control, as described, address this risk?

- It acts on the right part of the bow-tie: a preventive control on a cause, a mitigating control on a consequence.
- It covers the whole cause, not one case of it. A web application firewall rule set that covers known attack patterns does not cover a flaw in the application's own logic.
- It has an owner, and it says what happens when it fails or fires.

## Operating effectiveness

Does the control work in practice, over the period being rated?

- It has been tested, and the test is recent enough for the horizon.
- It ran throughout the period, without long gaps or exceptions.
- When it fired, someone acted.

## Evidence

| Evidence | Supports |
|---|---|
| A test result: a restore test, a failover drill, a penetration test, a load test | Operating effectiveness, for the date and scope of the test. |
| An audit report or assurance report | Design and operating effectiveness, for the scope the auditor states. |
| Monitoring data or alert records | Operating effectiveness, for the period covered. |
| An incident record where the control worked, or failed | Operating effectiveness, either way. |
| A design document or configuration | Design effectiveness only. It shows the control exists, not that it works. |
| A control owner's statement | Their judgement, labelled with their name and date. Weaker than any of the above, and said to be so. |
| "We have one" | Nothing. It is a claim that the control exists, and leads to a question asking for evidence. |

## Rating effectiveness

Use the organisation's effectiveness scale when the brief gives one. Otherwise use this default:

| Level | Meaning | Effect on the score |
|---|---|---|
| Effective | Designed for this risk and evidenced as operating over the period. | May lower the axis it acts on by up to two steps. |
| Partly effective | Designed for this risk, with gaps in design, coverage or evidence of operation. | May lower the axis by one step. |
| Ineffective or not evidenced | Not designed for this risk, shown to fail, or with no evidence. | No change. |

The effect is a ceiling, not a rule: the reason for each step is written down. The risk manager never assigns an effectiveness level without citing its evidence or the person whose judgement it is.
