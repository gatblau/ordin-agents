# Mapping to control catalogues

A mapping links each requirement to the controls in a recognised catalogue that cover the same ground. It is there for traceability and audit: it lets a reader see that a requirement is grounded in practice others recognise. It is made by identifier only. Control text is never copied, because the catalogues are copyrighted and their wording changes between editions.

## Which catalogues

Map only to the catalogues the brief or the organisation names. When none is named, map to none and say so; a mapping nobody asked for adds work and nothing to check against. The catalogues a brief commonly names:

| Catalogue | What it is | Identifier form |
|---|---|---|
| OWASP ASVS | A list of verifiable security requirements for applications, in three assurance levels from basic (L1) through standard (L2) to high (L3) | The chapter, section and item numbers of the edition named |
| ISO/IEC 27001 Annex A | The reference set of information security controls in the management system standard | The Annex A control number of the edition named |
| NIST SP 800-53 | A catalogue of security and privacy controls grouped into families | The family code and control number, with any enhancement number |
| CIS Controls | A prioritised set of safeguards grouped into controls, with implementation groups IG1, IG2 and IG3 | The control and safeguard numbers of the version named |

## Rules

- Name the edition or version once at the top of the output. Identifiers differ between editions.
- For ASVS, state the assurance level the brief sets, or ask for it. Map only to items at or below that level.
- One requirement may map to several controls, and one control to several requirements.
- When the right identifier is not certain, leave the mapping empty and write a question for the person who owns the catalogue. A wrong identifier misleads an auditor more than a missing one.
- Describe what a requirement secures in our own words. The identifier is the link to the catalogue's wording, for whoever needs it.
