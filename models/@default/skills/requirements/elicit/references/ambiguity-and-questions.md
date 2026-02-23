# Ambiguity and questions

How to find what the inputs leave unclear and how to ask about it.

## Vague words

Read the banned list in `references/banned-phrases.md` in the `specgen` skill's folder (`urn:ordin:default:skills:quality:specgen`) in full; every phrase in it is vague in a requirement too, and is replaced the way that list says. The patterns below are specific to requirements work and add to that list.

| In the input | What is missing | What to do |
|---|---|---|
| "fast", "quick", "responsive" | A time, a load and a measure. | Send to `nfr`; ask for the target. |
| "secure", "safe" | Which assets, which threats, which controls. | Record the need; hand the threats to the risk manager. |
| "easy", "intuitive", "user friendly" | Which users, which task, what success looks like. | Ask for the task and a measure, such as completion without help. |
| "all", "every", "any" | Whether there are exceptions. | Ask whether the rule has exceptions, and list them. |
| "should", "may", "ideally" | Whether it is required. | Ask whether it is a requirement or a wish; record the answer as a priority proposal. |
| "support", "handle", "manage" | The steps the solution takes. | Ask for the steps, or list the candidate steps and ask which apply. |
| "like the old system", "as today" | Which behaviours, exactly. | List the behaviours of the old system the inputs show, and ask which must stay. |
| "real time", "instantly" | A time limit. | Ask for the longest delay that is still acceptable. |
| "flexible", "configurable" | Who changes what, and how often. | Ask who configures it and which settings they need. |
| a figure with no unit or source | The unit and where it came from. | Quote it as given, and ask for both. |

## When to ask and when to assume

- Ask when the answer changes what is built, what is prioritised or what is counted.
- Record an assumption, with who can confirm it, when the work can go on and a wrong answer would be cheap to fix.
- Never fill the gap with a figure, a rule or a behaviour from general knowledge. A typical value from elsewhere is not a requirement here.

## How to write a question

Each question is written for the person who will answer it, in plain language:

1. **The question**, in one sentence, with no internal codes.
2. **Why it matters:** what changes depending on the answer.
3. **The options** the inputs suggest, each with its source.
4. **The trade-off**, in one sentence.
5. **A recommendation and its reasons**, when the evidence supports one; otherwise say there is none and what would settle it.
6. **Who can answer it.**
7. **What stays blocked** until it is answered.

## Question lists for common gaps

- **Users.** Who uses this? Are there roles that see or do different things? Who is left out on purpose?
- **Triggers.** What starts this? Can it start in more than one way?
- **Rules.** What are the limits, cut-offs and exceptions? Who decides when a rule does not fit?
- **Data.** What is kept, for how long, and who may see it? Where does it come from today?
- **Failure.** What happens when a step fails or a person changes their mind halfway?
- **Volumes.** How many, how often, at the busiest time?
- **Existing systems.** Which behaviour of today's system must stay, and which is there only by accident?
- **Done.** How will a person know this works?
