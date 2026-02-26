# Scalability

How to judge whether each tier grows to the load its targets give, and what happens beyond it.

## Questions per tier

- **Which way it grows.** Horizontal scaling adds more copies and needs work spread across them; vertical scaling makes one copy larger and stops at the largest size available. Prefer horizontal for any tier whose peak exceeds what one copy can carry, and say where a part can only grow vertically, such as a single database writer.
- **Where state sits.** A stateless service can add and lose copies freely. Session data, locks and caches kept inside a copy tie a user to it; move them to a shared store or say why they stay.
- **How data is divided.** Partitioning or sharding splits data by a key so each part grows on its own. Name the key and the hot spots it could create, such as one large tenant or one busy market.
- **What caching saves.** A cache cuts load on a slower store; say what it holds, how stale it may be, and what happens when it is empty after a restart.
- **What pushes back.** Back-pressure slows or refuses callers when a part is full, so it does not fall over. Name where it sits and what the caller sees.
- **What smooths the peak.** A queue between a caller and a slower worker lets the worker take work at its own rate. This is queue-based load levelling; say how long work may wait in the queue against the latency target.
- **What triggers growth.** Automatic scaling needs a signal that rises before the users feel it, such as queue depth or concurrent requests, and a limit. Scaling on a signal that lags, such as average processor use, arrives late for a sharp peak.

## Proving it

Name the tests that show each tier meets its throughput and latency targets:

- **Load test:** the expected peak, at the shape the targets give, held long enough to settle.
- **Stress test:** beyond the peak until something gives, to find what fails first and how.
- **Soak test:** normal load for many hours, to find leaks and slow growth in resource use.

A test proposed here is a need for the software engineer and, when it should be tracked, a catalogue entry for the requirements analyst.
