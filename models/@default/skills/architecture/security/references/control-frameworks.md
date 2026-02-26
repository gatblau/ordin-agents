# Control frameworks and reference structures

How to map controls to the frameworks the brief names, and the neutral terms for the structures every cloud estate needs.

## Frameworks named for mapping

Map controls to a framework only when the brief names it, or asks which framework applies. Cite each by its own control identifier; copy none of its text.

| Framework | What it is | How a control maps to it |
|---|---|---|
| ISO/IEC 27001 | An international standard for an information security management system, with a set of reference controls in its annex. | By annex control identifier. |
| NIST Cybersecurity Framework 2.0 | A framework of outcomes grouped into functions (govern, identify, protect, detect, respond, recover). | By function, category and subcategory identifier. |
| CIS Controls | A prioritised set of practical safeguards, grouped by implementation level. | By control and safeguard number. |
| OWASP ASVS | A standard of testable security requirements for applications, at three levels. | By requirement number and level. |
| PCI DSS | A standard for systems that store, process or transmit payment card data, for example a shop that takes card payments itself. | By requirement number, only when card data is in scope. |

When a brief names a framework not listed here, map to it in the same way. Mapping shows where a control sits in a framework; it never claims that the solution meets the framework, which is for a qualified assessor to say.

## Security reference architecture

A security reference architecture is a provider's recommended layout of security services and accounts. The neutral elements are:

- a separate place for security tooling, which workloads cannot change;
- a separate place for logs, which the systems that write them cannot change or delete;
- central identity, from which access to every workload place is granted;
- guard rails applied to every workload place from above, which a workload cannot remove;
- detection that watches every workload place and reports to the security place.

## Landing zone

A landing zone is the prepared base every workload is placed into: the account or project structure (often one per environment, and one per tenant or jurisdiction where residency or isolation requires it), central identity, network layout, logging and guard rails. The security architecture says which of these the solution relies on and which it needs added.

Each provider reference resource maps these neutral terms to that provider's names. The skill uses the neutral terms; it loads a provider reference only through the `platform` skill, when the brief names a provider.
