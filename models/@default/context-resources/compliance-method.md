---
apiVersion: ai.enterprise/v1
kind: context-resource
metadata:
  id: "urn:ordin:default:context-resources:compliance-method"
  name: Compliance method
  version: 1.0.0
  owner: gatblau
  description: "Terms and empty templates for regulatory compliance work: regulator, instrument, obligation, control, licence condition, transposition, equivalence, passporting, horizon scanning and gap analysis, with the jurisdiction profile and obligations register formats. It holds no regulation content. Load it when building or reviewing a jurisdiction profile, an obligations register or a cross-jurisdiction comparison."
---

# Compliance method

The terms and the two templates the architect uses to manage regulatory compliance. This file holds method only. It names no regulator, law, licence or country: those come from the industry and jurisdictions the person names, from the documents they provide, and from the official sources the architect cites. The procedure lives in the `compliance` skill.

Compliance analysis is not legal advice. The architect states that a control addresses an obligation; a qualified person confirms every interpretation before it binds the design.

## Terms

- **Regulator.** A public body with power to authorise, supervise and sanction activity in a sector or across sectors, within a jurisdiction. Its remit says which activities and which firms it covers.
- **Jurisdiction.** A territory whose law applies: a country, a region within one, or a group of countries that make law together.
- **Instrument.** A source of rules: primary law passed by a legislature, secondary regulation made under it, a regulator's rules or guidance, or a technical standard a rule refers to. Instruments rank: primary law outranks secondary regulation, which outranks guidance.
- **Supranational layer.** Law made by a group of countries that applies across them, either directly or only once each country writes it into its own law.
- **Transposition.** Writing a supranational instrument into a country's own law. Countries can transpose the same instrument differently, so each transposition is read on its own.
- **Obligation.** One thing an instrument requires, forbids, or asks to be reported, recorded or certified. An obligation is stated once, in plain language, with its source and article.
- **Licence condition.** An obligation attached to a particular licence or authorisation rather than to the law in general. It is read from the licence itself.
- **Control.** A measure that meets an obligation or reduces a risk: a design element, a process, or a check. A control is traced to the obligation it addresses and to the evidence that it works.
- **Equivalence.** A finding by one jurisdiction that another's rules achieve the same outcome, so a firm meeting one is treated as meeting the other for a stated purpose.
- **Passporting.** The right of a firm authorised in one jurisdiction to operate in another within the same group, without a second full authorisation.
- **Horizon scanning.** Watching for proposed and newly made rules, and for changes in how a regulator reads existing ones, so their effect can be assessed before they apply.
- **Effective date.** The date from which an obligation applies. A transition period is the time between a rule being made and its effective date, or the time allowed to move from an old rule to a new one.
- **Gap analysis.** A comparison of what the obligations require with what an existing system or process does, listing each obligation as met, partly met or not met, with evidence.
- **Compliance by design.** Building controls into the architecture from the start, such as audit trails, records that cannot be altered, consent, separation of duties, keeping only the data needed, and reporting interfaces.
- **Unverified.** The mark on any statement about a rule that does not cite an official source the architect has read in this task. Each unverified statement names the source to check.

## Jurisdiction profile template

One profile per jurisdiction in scope. Every cell cites its source; a cell the inputs do not answer reads "Open question" and goes to the Open questions list.

| Field | Content | Source |
|---|---|---|
| Jurisdiction | | |
| Industry and activities in scope | | |
| Organisation's role here | | |
| Regulators and their remits | | |
| Licence or authorisation types | | |
| Key instruments, with references and versions | | |
| Supranational layers and their transposition | | |
| Data residency and localisation | | |
| Record retention | | |
| Reporting duties and frequencies | | |
| Certification or testing of systems | | |
| Approval needed before change | | |
| Local presence requirements | | |
| Incident notification deadlines | | |
| Sanctions | | |
| Last reviewed | | |

## Obligations register template

One obligation per row. Identifiers take the form `OBL-<JUR>-<NNN>`, where `<JUR>` is a short code the brief or the person sets for the jurisdiction. Regulatory constraints derived from a row keep its identifier.

| Field | Content |
|---|---|
| ID | |
| Jurisdiction | |
| Source and article | Instrument, article or section, regulator, version or date |
| Statement | One obligation in plain language |
| Type | prohibition, requirement, reporting, record keeping or certification |
| Affected capabilities | Catalogue capability IDs |
| Owner | |
| Verification method | How meeting it is shown |
| Status | Draft, Confirmed by a qualified person, or Superseded |
| Verified | Yes, with the source read, or Unverified, with the source to check |
| Review date | |
