# Principle format

The default fields for one principle. The format follows the principle template in TOGAF, described here in our own words. A brief's own format wins.

## Fields

| Field | Content |
|---|---|
| Identifier | `P-<NN>`, numbered in the order principles are added and never reused. A retired principle keeps its number. |
| Name | A short noun phrase a person can say in a meeting, such as "Variation as configuration". |
| Statement | One sentence saying how the organisation chooses to build. It passes the checks in `testable-statements.md`. |
| Rationale | Why the organisation holds this principle, naming the goal, need or pain point it comes from and where that is written. |
| Implications | What designs and teams must do, or stop doing, because of it. Each implication is something a reviewer could look for in a design. |
| How conformance is tested | The question a reviewer asks of a design section or an ADR, and what answer counts as conforming. |
| Exceptions | Who may grant a waiver, what a request must say, and how long a waiver lasts before it is reviewed. |
| Sources | Every input the principle came from, by document and section, interview and date, or recalled fact and its source. Never empty. |
| Status | `Draft` (written by the architect), `Proposed` (a testable rewrite waiting for the person who gave the slogan), `Agreed` (a person with the authority the brief names has accepted it), `Retired` (kept for the record, with the date and the reason). Only a person moves a principle past Draft or Proposed. |

## Example

An invented booking system whose goals include opening in a new country every year.

```yaml
- id: P-04
  name: Variation as configuration
  statement: >
    A rule that differs between countries is held as a configuration or policy value with one
    entry per country, and the code that applies it is the same in every country.
  rationale: >
    The business plan (goals.md, section 2) adds one country a year; each new country should need
    new configuration and no new release.
  implications:
    - A design names every value that differs between countries and where it is configured.
    - A code path that tests which country it runs in fails review.
  conformance-test: >
    Does any design section or ADR branch on the country? Conforms when every difference is a named
    configuration value.
  exceptions: >
    The head of architecture may grant a waiver for one country for up to two releases; the request
    names the value that cannot yet be configured and the plan to make it so.
  sources:
    - goals.md, section 2
  status: Draft
```
