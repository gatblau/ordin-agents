# Utility tree

A utility tree sorts the scenarios so that the ones that matter most and are hardest to meet get attention first. The idea comes from ATAM, described here in our own words.

## Shape

- The root is the overall quality the solution must have.
- The first level holds the quality attributes the scenarios cover, such as availability, performance, security, recoverability, modifiability and cost.
- The second level holds refinements of each attribute, such as "availability during peak season" or "recovery of the ledger".
- The leaves are the scenarios, by identifier.

## Ratings

Each leaf carries two ratings, each High, Medium or Low:

- **Business value:** how much harm follows if the scenario is not met, from the inputs (a business impact analysis, a contract, the catalogue's priority).
- **Technical risk:** how hard the scenario is to meet with the designs being considered, and how little the team knows about meeting it.

Each rating gives its reason in one sentence. A rating the inputs do not support is marked Assumption.

## Reading the tree

List the scenarios rated High on both first; they are the drivers the design must answer before anything else. High value with Low risk can wait for normal design work. Low value with High risk is a question for a person: whether the scenario is worth the effort.

Write the tree as a nested list or a table with the attribute, the refinement, the scenario identifier and the two ratings.
