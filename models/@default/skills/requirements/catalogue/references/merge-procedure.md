# Merge procedure

How to turn several requirement lists into one catalogue. The steps run in this order, because each one needs the one before it.

## 1. Collect

- Take every requirement from every input, one per line, with its source: document and section, interview or workshop and date, or source system with its evidence tag.
- Keep the source's own wording beside the rewritten description until the merge is done, so a reviewer can check nothing was lost.
- Give each line a working number. Working numbers are thrown away once identifiers are given out.

## 2. Map

- Map each line to one capability in the capability map, at the deepest level that fits.
- A line that fits two capabilities says two things. Split it into two lines, each with the same source.
- A line that fits no capability is a question about the map. Record it as an open question for the `capmap` skill to resolve, and keep the line out of the catalogue until it is mapped.

## 3. Find duplicates

Two lines are duplicates when a tester could check both with the same acceptance criteria. Look for them inside each capability, in this order:

1. The same behaviour in different words ("customer cancels an order" and "order can be cancelled by the buyer").
2. The same behaviour at different levels of detail. The more detailed line wins as the description, and the broader one stays as a source.
3. The same behaviour from different source systems. These are duplicates only if the systems do the same thing; when they differ, they are options (see `buckets-and-options.md`).

Lines that look alike but differ in who acts, what triggers them or what they change are not duplicates. When unsure, keep both and add an open question asking whether they are the same need.

## 4. Merge

- Merge each set of duplicates into one entry.
- The entry keeps **every** source and **every** evidence tag from the set, in `sources`. A merge that loses a source has lost traceability.
- The description follows the clearest and most complete line. When no line is complete on its own, combine them, and check the result still passes the checks for a good requirement.
- Record the merge in the catalogue's merge log: the working numbers merged and the entry they became.

## 5. Check against principles and constraints

- For each entry, find every principle and constraint the brief supplies that the entry touches.
- Record each in `principles-check` with its identifier and `consistent` or `conflicts`.
- A conflict gets a one sentence reason that names what in the entry clashes with what in the principle.
- A conflicting entry is kept and flagged. Removing it would hide the conflict from the person who must decide.
- When the brief gives principles with no identifiers, number them `P-01`, `P-02` and so on in the order given, and say so in the catalogue.

## 6. Give out identifiers

- Use the `<PREFIX>-<CAP>-<NNN>` scheme from the catalogue schema.
- Number entries within each capability in the order they appear in the capability map's description, then by source order.
- An identifier, once given, is never reused, even for an entry later merged away or removed.
- In an update to an agreed catalogue, existing entries keep their identifiers, and new ones continue each capability's numbering.

## 7. Prioritise

Propose a priority and horizon for each entry, using the `prioritise` skill's rules. Every priority and horizon is marked "proposed" with a reason until a person confirms it.

## Conflict report

The catalogue ends with a conflict report, one row per conflict:

| Conflict | Entries or sources | Kind | Recommendation | Decided by |
|---|---|---|---|---|
| What clashes, in one sentence | The identifiers and sources involved | Between sources, with a principle, or between entries | The option recommended and the reason | The role the brief names, or "open" |

Kinds of conflict to look for:

- **Between sources:** two systems or stakeholders want different behaviour for the same need.
- **With a principle or constraint:** an entry breaks a supplied principle.
- **Between entries:** two entries cannot both be met (one asks for every order to be kept for ten years, another for customer data to be deleted on request).
