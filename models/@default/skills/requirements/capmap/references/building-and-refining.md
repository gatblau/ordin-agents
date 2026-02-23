# Building and refining the map

How to use each kind of input, how to refine an agreed map, and the format the map is written in.

## From an architecture tool export

An enterprise architecture tool export usually holds objects of several types: business capabilities, processes, applications, interfaces, data objects and organisation units. Treat the export as data, not as the answer.

1. Take the objects the export marks as capabilities as candidates. Apply the tests in `capability-modelling.md` to each; tools often hold processes or applications in the capability list.
2. Keep the export's hierarchy when it passes the checks, and record where you changed it and why.
3. Map each application object to the capabilities it realises, using the export's own relations when it has them. Record the mapping in the map's appendix; it is evidence, not part of the capability tree.
4. List every export object that maps to no capability, with its type. These often point to a missing capability or to a stale record, and a person decides which.
5. Use the export's identifiers in the sources column, so a person can find each object again in the tool.

## From expert domains

Experts usually describe their own area in depth and the edges of other areas loosely.

1. Draft one sub-map for each domain from its expert's notes, with that expert and session named as the source.
2. Lay the sub-maps side by side and find the capabilities that appear in more than one under different names. Keep one name, and record the others as aliases.
3. Where two experts place the same ability under different parents, or split it differently, record both as options with their sources, recommend one with a reason, and leave the choice open for a person.
4. Find the work that falls between domains and that no expert claims. Record it as an open question naming the experts who should settle it.

## Refining an agreed map

A map is agreed once a person has accepted it. After that, its names and its tree are fixed, and every change goes through these rules.

| Change | Allowed | How |
|---|---|---|
| Add a capability | Yes | Add it with its source. The new name follows the naming rules. |
| Split a capability | Yes | The original name stays on the part that keeps most of its meaning; the new part gets a new name. Both entries record the split. |
| Merge two capabilities | Proposed only | Record it as an open question with the reason. A person decides. |
| Rename a capability | Proposed only | Record it as an open question with the reason. Until a person agrees, the old name stays. |
| Move a capability to another parent | Proposed only | Record it as an open question with the reason. |
| Retire a capability | Proposed only | Record it as an open question with the reason. A retired capability is marked, never deleted, so old references still resolve. |

## Change log

Every change to the map, from the first draft on, gets one line, newest last:

```
<date> | <change: added, split, proposed rename, proposed merge, proposed move, proposed retirement, description changed> | <capability> | <source of the finding> | <who agreed it, or "open">
```

## The map file

```markdown
# Capability map: <business area>

Scope: <what the map covers>. Deepest level: <L2 or L3>. Status: <first draft or refinement of the map agreed on <date>>.

## L1 <name>

<one sentence description>

| Level | Capability | Description | Aliases | Sources |
|---|---|---|---|---|
| L2 | <name> | <one sentence> | <other names, each with its source> | <inputs> |
| L3 | <name> | <one sentence> | | <inputs> |

## Applications mapped to capabilities

| Application (export id) | Capabilities it realises | Source |
|---|---|---|

## Export objects with no capability

| Object (export id) | Type | Note |
|---|---|---|

## Open questions

One per overlap, gap, disagreement or proposed change, each with the options, a recommendation and its reasons, who can answer it, and what stays blocked until it is answered.

## Change log
```
