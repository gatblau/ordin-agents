# Network, detection and supply chain

How to segment the network, see what happens, respond to it, and protect what the solution is built from.

## Segmentation

- Each security zone is a separate network segment. Only the flows the zone model allows are open between segments; everything else is refused by default.
- Inspect traffic at each boundary in proportion to the trust it crosses: the edge facing the internet filters requests and absorbs floods; internal boundaries check the caller's identity.
- Administrative access reaches systems only through a dedicated path with its own authentication and recording, never directly from the internet.
- Outbound traffic is limited to named destinations, so a compromised component cannot send data anywhere it likes.

## Logging

- Log authentication, authorisation decisions, privileged actions, changes to configuration and access to restricted data, each with the identity, the time and the outcome.
- Never log secrets, credentials or restricted data in clear.
- Send logs to a store the systems that produced them cannot change or delete, and keep them for the period the constraints set.

## Detection and response

- Name what is watched, what raises an alert, and who receives it, for each zone.
- Prefer alerts on behaviour that should never happen, such as an AI agent calling a tool outside its scope, over alerts on volume alone.
- Say how a component is isolated, a credential revoked and a key rotated during an incident, and who decides.
- Incident notification deadlines come from the obligations register, with their identifiers, through the continuity arrangements in the resilience assessment.

## Supply chain

- Know what the solution is built from: keep a list of components and their versions for each release.
- Take dependencies and images only from sources the organisation trusts, and check them before use.
- Build in a pipeline whose own access is limited, and sign what it produces so a deployment can check where an artefact came from.
- Review the access each supplier and third-party service has, and say what happens when one is compromised.
