# Regulatory constraints

How regulatory constraints come from the `compliance` skill's obligations register and keep the trail back to it.

## From the register

1. Read the obligations register in full (`obligations-register.md` in the task's folder, or the path the brief gives).
2. For each obligation that limits design choices, such as where data lives, what must be recorded, how long records are kept or who may approve a change, write a constraint. An obligation that asks the solution to do something new is a requirement and goes to the requirements analyst with its obligation identifier.
3. The constraint's source names the obligation identifier first, then the instrument and article the register gives. When several obligations lead to one constraint, it names them all.
4. An obligation marked Unverified gives no constraint. It is listed in the open questions with the source to check, and the hand-offs ask a qualified person to confirm it.
5. When an obligation changes or is removed in a later register, every constraint that names it is marked for review in the new version of `constraints.md`.

## When there is no register

When an input states a regulatory limit and no register exists, record it as a constraint with the input as its source, mark it for the `compliance` skill to add the obligation to the register, and say so in the reply. A regulatory limit the inputs do not state is never added from the agent's own knowledge; it is an open question.

## Example

An invented register row `OBL-NM-003`, from the invented Northmark Bookings Act 2024, article 4(2), says a provider keeps a record of every booking change for five years. The constraint reads: "Every booking change is kept as a record for at least the retention period set for the market", with source `OBL-NM-003`, and the retention period becomes the configuration value `booking_change_retention`, five years for Northmark.
