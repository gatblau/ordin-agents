# Approval and risk

How to decide what a person approves, and how to record the risks of an agent acting in the product.

## Oversight patterns

| Pattern | The agent | A person | Fits when |
|---|---|---|---|
| Approves before | Proposes an action and waits. | Approves, changes or refuses before anything happens. | The action is hard to undo, moves money, or changes someone's rights or position. |
| Watches | Acts on its own. | Sees what it did, and can stop it or reverse the result. | The action is easy to undo, low in value, and wrong results are found quickly. |

Choose the pattern from the inputs. When the inputs do not settle it, propose **approves before** and say why, because it is the safer default, and record the choice as an open question.

## Approval triggers

A use case is flagged **needs explicit human approval**, and uses the approves before pattern, when the agent's action:

1. **Moves money:** pays, refunds, charges, transfers or credits any amount.
2. **Changes a customer's legal or financial position:** accepts or ends a contract, changes a price, a limit, a term or an entitlement, writes off a debt.
3. **Touches a regulated decision:** an outcome the brief or the architect names as regulated, such as credit, insurance, employment, health or eligibility for a service.

The flag stays even when the brief asks for full automation. The analyst records the request, keeps the flag, and puts the conflict to a person as an open question.

## What the approval names

- The role that approves, not a named person.
- The step at which they approve.
- What they see before deciding: the agent's proposal, the inputs it used, the rule it applied.
- What happens when they refuse, and what the customer is told.
- What happens when nobody approves within the time the inputs give; with no time given, a placeholder and a question.

## Risks to look for

For each use case, check the inputs for these and record each one that applies:

- **Wrong action:** the agent proposes or takes the wrong action. What limits the harm?
- **Data misuse:** personal or regulated data used beyond its purpose, or shown to the wrong person.
- **Instructions in content:** text inside a document, message or record the agent reads that tries to change what it does.
- **Unfair outcomes:** one group of customers treated worse than another.
- **Over-reliance:** approvers who stop checking because the agent is usually right.
- **Unexplained outcomes:** a customer or a regulator asks why, and nobody can say.

Record each with a mitigation from the inputs. A risk with no mitigation in the inputs is recorded with the mitigation open and handed to the risk manager, who keeps the register.
