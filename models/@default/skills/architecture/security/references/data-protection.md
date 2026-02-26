# Data protection

How to protect data by class, in transit, at rest and in where it is kept.

## Classification

Use the data classification scheme the inputs give. When there is none, propose four classes as an assumption with a question for the data owner: public, internal, confidential, and restricted (data whose loss causes legal or serious harm, such as payment or health data). Every data store in the design gets a class, and the class sets the controls below.

## Encryption

- **In transit:** every connection across a boundary is encrypted, and connections inside a zone are encrypted for confidential and restricted data. Name where encryption ends, because data is readable at that point.
- **At rest:** every store of confidential or restricted data is encrypted. Say who controls the keys: the platform, the organisation, or the organisation with keys held outside the platform. The choice affects residency and the ability to cut off access.
- **Field level:** for the most sensitive fields, encrypt or tokenise them in the application so a database reader sees only ciphertext or a token.

## Keys and secrets

- Keep keys in a dedicated key management service and secrets in a secrets store. Never in code, configuration files or images.
- Give each key one purpose and rotate it on a stated schedule and after any suspected exposure.
- Separate the people who manage keys from the people who can read the data.
- Prefer credentials issued for each use and expiring quickly over stored secrets.

## Residency

Where the constraints restrict where data may be stored or processed, place every store, replica, backup, log and cache holding that data inside the permitted locations, and say how each one is checked. Logs and backups are where residency is most often broken without anyone noticing. Each residency control names its constraint identifier.

## Minimisation and retention

Collect and keep only the data a requirement needs. Retention periods come from the constraints or obligations, with their identifiers; deletion is designed as carefully as storage.
