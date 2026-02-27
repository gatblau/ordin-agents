# Decomposition into a data-flow diagram

The data-flow diagram is the map the threats are found on. It shows what the solution is made of and how data moves, with enough detail to place each element in a zone and see where flows cross a boundary.

## The four element types

| Type | What it is | Examples |
|---|---|---|
| External entity | Something outside the solution's control that sends or receives data | A customer's browser, a payment provider, a partner system |
| Process | Code that acts on data | An API, an order service, an AI agent |
| Data store | Where data rests | A database, a file share, a queue, a cache, a log store |
| Data flow | Data moving between two elements | A request, a response, a message, a file transfer |

Every element gets a short identifier, such as `E1` for an external entity, `P1` for a process, `D1` for a data store and `F1` for a flow, and keeps it in every later version of the model. Data never moves directly between two data stores or between two external entities; a process sits between them. A diagram that shows otherwise is missing a process.

## Level of detail

Start with one diagram for the whole solution. Split a process into a second diagram only when its parts sit in different zones or handle different assets. Stop splitting when a further split would not change which zone an element sits in or which boundary a flow crosses.

## Drawing it

Draw the diagram in Mermaid inside the Markdown, with each trust boundary as a subgraph. A `.drawio` file is written as well only when the brief asks for one. The example below is an invented online shop.

```mermaid
flowchart LR
  E1[Customer browser]
  E2[Payment provider]
  subgraph Edge
    P1[Public API]
  end
  subgraph Application
    P2[Order service]
  end
  subgraph Data
    D1[(Order database)]
  end
  E1 -->|F1 order request| P1
  P1 -->|F2 validated order| P2
  P2 -->|F3 read and write orders| D1
  P2 -->|F4 payment request| E2
  E2 -->|F5 payment result| P2
```

## What to take from the design

Read the design's system context for the external entities, its components for the processes, its data section for the data stores, and its interfaces for the flows. When a flow's direction, protocol or data is not in the design, draw the flow and mark the missing part as a question for the architect. Never add a component the design does not show.
