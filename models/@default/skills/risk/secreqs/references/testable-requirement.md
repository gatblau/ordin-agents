# Writing a testable requirement

A security requirement is useful only if someone can show it is met. Each one has a description that passes the catalogue schema's checks, acceptance criteria that a person or a test can apply, and a verification method.

## The description

- One requirement per entry. Two outcomes joined by "and" are two entries.
- State the outcome, the scope and the condition: "The order API returns an order only to the customer the order belongs to." Name the interface, data or action it applies to.
- Use "must" for the obligation. Avoid words that cannot be tested: secure, robust, appropriate, adequate, best practice.
- Name no product, library or configuration. Those are the architect's.

## Acceptance criteria

Write each as a Given, When, Then statement or a plain statement that a test can pass or fail:

- Given a signed-in customer, when they request an order that belongs to another customer, then the API refuses the request and returns none of the order's data.
- Given any refused order request, when the security log is read, then it holds the caller, the order number asked for and the time.

Each requirement has at least one criterion for the case it permits and one for the case it refuses.

## Verification method

Name how the requirement will be shown to be met, choosing one or more:

| Method | When it fits |
|---|---|
| Test | Behaviour that an automated or manual test can exercise through the interface |
| Review | Design, configuration or process that a person checks against the requirement |
| Scan | A property a tool can check across the code or the environment, such as the software engineer's `secscan` |
| Penetration test | Behaviour that only an attempt to break it can show, usually at a trust boundary |

The method names what will be done to show it. No verification result is ever written until the evidence exists.
