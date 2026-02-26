# Constraint format

The default fields for one constraint. A brief's own format wins.

## Fields

| Field | Content |
|---|---|
| Identifier | `CON-<NNN>`, numbered in the order constraints are added and never reused. |
| Category | One category from `constraint-categories.md`. |
| Statement | One sentence saying what the solution must or must not do, or where it must stay, in plain language, readable without the source beside it. |
| Source | The document, section and version or date the constraint comes from. A regulatory constraint names its obligation identifier first, then the instrument and article the register gives. Never empty. |
| Scope | All markets, tenants or deployments, or the named ones it applies to. When it differs between them, the configuration value from `variation-as-configuration.md`. |
| How to verify | What a reviewer looks for in a design, a test or a running system to show the constraint is met. |
| Owner | The person or role who can confirm the constraint and grant a waiver. When the inputs do not say, an open question. |
| Status | `Draft` (written by the architect), `Confirmed` (the owner has confirmed it), `Waived` (a person has granted a waiver for a named design, with its date and review date). Only a person moves a constraint past Draft. |

## Example

An invented payments service run in Northmark and Southmark, two invented countries.

```yaml
- id: CON-007
  category: Regulatory
  statement: >
    Payment records for customers of a market are stored in that market's own region.
  source: OBL-NM-012 (Northmark Payments Act 2023, article 9); OBL-SM-004 (Southmark Payments Order 2022, article 3)
  scope: >
    Northmark and Southmark; the storage region is the configuration value payment_record_region,
    one entry per market.
  verify: >
    The design names the region for each market's payment records, and a test writes a record for
    each market and reads back its storage region.
  owner: Head of compliance
  status: Draft
```
