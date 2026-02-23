# IFPUG counting

A working summary of IFPUG function point analysis, the method standardised as ISO/IEC 20926. It is written as rules to apply, in our own words; it is not the standard's text, and where the standard and this summary seem to differ, the standard wins and the count says so.

## Purpose, scope and boundary

- **Purpose:** why the count is made (to estimate a new build, to size a release, to measure what was delivered). It decides what is in scope.
- **Scope:** the functions included, for example one horizon or the whole catalogue.
- **Boundary:** the line between the software counted and everything outside it, drawn from the user's point of view. Users, other systems and devices sit outside. Every count states its boundary in one or two sentences.

## Data functions

A data function is a group of data a user would recognise as one thing ("orders", "customers", "price list"), counted once.

| Type | Test |
|---|---|
| **ILF** (internal logical file) | The software inside the boundary keeps it: at least one of its own processes adds, changes or deletes it. |
| **EIF** (external interface file) | The software only reads it, and it is kept by another system outside the boundary. |

Rules:

- A group is counted as an ILF or an EIF, never both, within one count.
- Technical tables (keys, logs, caches, join tables a user never sees) are not data functions. Their fields belong to the user group they serve.
- Code tables a user maintains (a list of countries the business edits) may be an ILF; fixed lists that never change usually are not counted at all. Record the choice as an assumption.

**DET:** each unique field a user recognises, counted once per function. **RET:** each user recognisable subgroup within the data function (an order and its order lines is one ILF with two RETs).

**Complexity of ILF and EIF:**

| RET \ DET | 1 to 19 | 20 to 50 | 51 or more |
|---|---|---|---|
| 1 | Low | Low | Average |
| 2 to 5 | Low | Average | High |
| 6 or more | Average | High | High |

## Transactional functions

A transaction is the smallest process a user would call complete, leaving the business in a consistent state. Classify it by its **main purpose**:

| Type | Main purpose | Signs |
|---|---|---|
| **EI** (external input) | To keep data or change behaviour, using data or control information from outside. | Adds, changes or deletes an ILF; sets a mode. |
| **EO** (external output) | To send data outside with some processing on the way. | Calculates or derives a value, changes an ILF, creates derived data, or changes behaviour. |
| **EQ** (external inquiry) | To send data outside by retrieving it, with no processing beyond selection. | Reads one or more ILFs or EIFs; no calculation, no derived data, no change. |

Rules:

- Two processes are separate transactions when they differ in their fields, the files they touch or their processing logic. Different screens alone do not make different transactions.
- Add, change and delete of the same data are usually three EIs.
- A report with totals is an EO; the same list with no totals is an EQ.
- A drop-down list filled from a file is an EQ only when the user sees it as a separate query in its own right; record the choice.

**DET:** each unique field crossing the boundary in or out, plus one for the ability to act (a button or a command) and one for messages the process can show. **FTR:** each ILF or EIF the transaction reads or keeps.

**Complexity of EI:**

| FTR \ DET | 1 to 4 | 5 to 15 | 16 or more |
|---|---|---|---|
| 0 or 1 | Low | Low | Average |
| 2 | Low | Average | High |
| 3 or more | Average | High | High |

**Complexity of EO and EQ:**

| FTR \ DET | 1 to 5 | 6 to 19 | 20 or more |
|---|---|---|---|
| 0 or 1 | Low | Low | Average |
| 2 or 3 | Low | Average | High |
| 4 or more | Average | High | High |

## Weights

| Type | Low | Average | High |
|---|---|---|---|
| ILF | 7 | 10 | 15 |
| EIF | 5 | 7 | 10 |
| EI | 3 | 4 | 6 |
| EO | 4 | 5 | 7 |
| EQ | 3 | 4 | 6 |

**Unadjusted function points (UFP)** are the sum of the weights of every counted function.

## Value adjustment factor

The older practice rated fourteen general system characteristics from 0 to 5 and multiplied the UFP by 0.65 plus one hundredth of their total, giving a factor between 0.65 and 1.35. The ISO standard counts only the unadjusted size, and non-functional needs are better sized separately (see SNAP in `early-counting.md`). So:

- Report UFP as the count.
- Apply the factor only when the brief asks for it, for example to compare with older counts, and then show both figures and say which is which.
