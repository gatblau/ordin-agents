# Controls for AI agents

Controls for any AI agent that acts inside the solution: one that reads data, calls tools or takes actions on behalf of users or staff. They meet the requirements the risk manager derives for threats such as prompt injection and excessive agency. No model is named; the controls hold whichever model is used.

## Identity and permissions

- Each agent has its own identity, separate from the people it acts for, so its actions can be logged, limited and revoked on their own.
- Each agent gets only the tools and data its task needs. Scope each tool permission to the operation and the resources, such as reading the orders of the one customer it is serving.
- When an agent acts for a person, it acts with no more access than that person has.
- Credentials an agent uses are short-lived and issued for the task.

## Human approval

- Name every action that needs a person's approval before it takes effect: moving money, changing a record of legal weight, sending something outside the organisation, or any action the requirements mark as needing it.
- The approval step shows the person what the agent will do, with the data it will use, and the agent cannot carry out the action without it.
- Record who approved, when, and what they saw.

## Guardrails

- Treat every input an agent reads, including documents, web pages and tool results, as data that may carry instructions. Instructions found in data are never followed.
- Check what the agent produces before it reaches a user or a tool: block restricted data, unsafe content and actions outside the agent's scope.
- Set limits on how much an agent can do in a period, such as the number of actions or the value moved, and stop it when a limit is reached.

## Model governance

- Record which model and version each agent uses, who approved it, and how a change of model is tested before release.
- Keep the evaluations that show an agent behaves as required, and run them again when the model, the prompts or the tools change.
- Log each agent's inputs, tool calls and outputs, within the logging rules for restricted data, so its behaviour can be reviewed.
