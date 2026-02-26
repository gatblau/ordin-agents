# Identity and access

How to design identity and access for each kind of identity the solution has.

## Kinds of identity

| Kind | Who or what | Design questions |
|---|---|---|
| Workforce | Staff, contractors and administrators. | One identity source for all staff; strong authentication for everyone and phishing-resistant authentication for administrators; access by role, granted for a need and removed when the need ends; administrative access through a separate path with its own approval. |
| Customer | People who use the product. | How they register and recover an account; the strength of authentication matched to what the account can do; consent and the data the identity carries; protection against credential stuffing and account takeover. |
| Service | Services, jobs and pipelines that call each other. | An identity per service, never a shared account; short-lived credentials issued by the platform, so no key is stored; each call authenticated and then authorised for the operation it asks for. |
| AI agent | An AI agent that reads data or takes actions in the solution. | See `ai-agent-controls.md`. An agent has its own identity, never a person's borrowed one, so its actions can be told apart and limited. |

## Authorisation

- Decide each request on who is asking, what they ask to do, and to which resource. Checking only that the caller is signed in leaves every resource open to every signed-in caller.
- Prefer one policy decision point that every service consults over rules repeated in each service, so a change is made once.
- Record every grant and every privileged action with the identity that made it.

## Access lifecycle

Grant, review and remove. Name who approves each grant, how often access is reviewed, and what removes access when a person leaves or a service is retired.
