# Count sheet and pitfalls

## Count sheet format

```markdown
# Function point count: <scope>

- Purpose: <why the count is made>
- Boundary: <what is inside and who or what is outside>
- Method: <IFPUG detailed, NESMA estimated or NESMA indicative, per area if mixed>
- Source: <catalogue, feature list or design, with version>

## Data functions

| Function | Type | Entries | DET | RET | Rating | Weight | Horizon |
|---|---|---|---|---|---|---|---|

## Transactions

| Function | Type | Entries | DET | FTR | Rating | Weight | Horizon |
|---|---|---|---|---|---|---|---|

## Totals

| Horizon | ILF | EIF | EI | EO | EQ | UFP |
|---|---|---|---|---|---|---|

## Assumptions

1. <one per line, numbered, each naming the rows it affects>

## Corrections to the catalogue

| Entry | Was | Now | Reason |
|---|---|---|---|
```

Rules for the sheet:

- **Entries** lists the catalogue identifiers each function comes from, so the count traces to the catalogue.
- In an early count, leave DET, RET and FTR blank and give the rule's rating.
- Every row whose classification or rating could go either way points to an assumption by number.

## Pitfalls

**Counting a shared file twice.** Two features both use "customers". It is one ILF, counted in the first horizon that needs it. Each later feature counts only its own transactions against it.

**Counting technical functions.** Logins as a security mechanism, audit logs, caches, retries, batch housekeeping and backups are not user functions. They are left out and, when they matter for effort, flagged for SNAP or for the estimate's assumptions. A login is counted only when the user sees it as a business process with its own data (for example managing their own profile).

**Counting screens instead of processes.** One process shown on two screens is one transaction. Two processes on one screen are two.

**Counting a list and a report as the same.** A list with no calculation is an EQ; add totals or derived values and it is an EO.

**Splitting data by storage.** One user data group stored in several tables is still one data function, with RETs for its subgroups.

**Interactions an AI agent starts.** An AI agent acting in the product is a user of the functions it calls, inside or outside the boundary as the count states:

- When the agent sits outside the boundary, each process it starts is classified like one a person starts: an agent that issues a refund through the order system is an EI on the order system's side.
- When the agent sits inside the boundary, what it sends out to people or other systems is classified by what crosses the boundary: a drafted reply shown to a person for approval, with derived content, is an EO.
- The agent's own model, prompts and memory are not data functions unless a user maintains them as business data (for example a set of approved answers the business edits). Record the choice as an assumption.
- Never count the agent's internal reasoning steps as transactions.

**Counting what is not in scope.** A function in a later horizon, a Drop candidate or a Gaps item is not counted in the current scope. Gaps items appear in the assumptions as scope that could add size.
