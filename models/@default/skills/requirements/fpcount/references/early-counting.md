# Early counting and other size methods

## Choosing the method by detail

| What the inputs give | Method | Typical use |
|---|---|---|
| Only the main data groups ("orders", "customers", "products") | NESMA indicative | A first size from a wish list or a capability map |
| Every function, named and classified, without its fields | NESMA estimated | A size from a feature list or a catalogue |
| Every function with its fields and files | IFPUG detailed (`ifpug-counting.md`) | A size from a design |

When some areas are detailed and others are not, count each area by the method its detail allows, and give the method per row in the count sheet. The brief may name a method; then it wins.

## NESMA indicative

Counts only the data functions, then applies a fixed number of points to each, standing in for the transactions that usually go with them:

- each ILF counts 35;
- each EIF counts 15.

Rules:

- Identify ILFs and EIFs by the same tests as a detailed count.
- The result is a rough size for the whole scope; never split it per entry.
- State it as indicative, and expect a wide range when it feeds an estimate.

## NESMA estimated

Identifies every function and its type, then rates complexity by rule instead of counting fields:

- every ILF and EIF is rated **low** (7 and 5);
- every EI, EO and EQ is rated **average** (4, 5 and 4).

Rules:

- Classify every function as a detailed count would. The classification matters more than the rating.
- Where the inputs clearly show a function is large (many fields, many files), the count may note it, but keeps the rule's rating and lists the note as an assumption.
- Estimated counts are usually close to detailed ones for a whole system; for a single small feature they can be well off. Say so when sizing one feature.

## COSMIC

COSMIC (ISO/IEC 19761) measures size by counting data movements (entries, exits, reads and writes) of each functional process, in COSMIC function points. Mention it when:

- the software is mainly real time, embedded or event driven;
- most of the work is between systems rather than with people;
- the brief names it or compares with COSMIC counts.

Never mix COSMIC and IFPUG figures in one total.

## SNAP

The software non-functional assessment process (SNAP), published by the same body as IFPUG, sizes non-functional work (such as security, performance tuning, data handling, interfaces) in SNAP points, separately from function points. Mention it when a large share of the work is non-functional and the estimate needs that work sized. A SNAP count is its own figure, never added to UFP.

## Per horizon or release

- Count per horizon or release, using the catalogue's proposed or confirmed horizons, and say which.
- A data function first needed in H1 is counted in H1. A later horizon that only reads or extends it counts the new transactions, not the file again, unless it adds a new data group.
- The total for all horizons equals the sum of the horizons.
