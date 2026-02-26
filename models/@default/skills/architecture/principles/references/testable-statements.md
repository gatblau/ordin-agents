# Testable statements

How to tell a principle from a slogan, how to rewrite a slogan, and how to keep the set small.

## The checks for one statement

A statement passes when a reviewer could read a design section and say whether it conforms. In practice it:

- names a choice a design makes, such as where data lives, how parts talk to each other, or who owns what
- could be broken by a reasonable design, so that it rules something out
- holds no adjective that each reader would judge differently, such as modern, flexible, simple, scalable or best of breed
- holds no figure; when it relies on a target, it names the target's identifier from the `drivers` skill's file
- fits in one sentence

A statement that fails any check is a slogan.

## Rewriting a slogan

1. Ask what the person who wrote it wants to stop happening, or wants to make normal. The inputs often say; when they do not, that is the question to ask.
2. Write that as a choice a design makes, and check it against the list above.
3. Keep the original words beside the rewrite, mark the rewrite Proposed, and ask the person whether it says what they meant. Offer a second rewrite when the slogan can be read two ways.

For example, "the system must be flexible" can mean that new products need no code change, or that any part can be replaced by another supplier's. These lead to different principles: "A new product is added by configuration and needs no release", or "Each capability is reached only through its published interface, so it can be replaced without changing its callers". The question asks which one the person meant, or whether both.

## Keeping the set small

- Aim for five to ten principles. More than ten are hard to remember and rarely all applied; fewer than five usually leave common choices open.
- No two principles cover the same choice. When two do, merge them and keep both sets of sources.
- Check each pair for tension: whether a design could meet both at once. When one cannot, say so, and put the order between them to a person with a recommendation.
- A principle that every design would meet without effort rules nothing out. Drop it, or rewrite it so it does.
