# Reversibility

How costly a choice is to undo decides how much evidence and review it needs before a person makes it.

## One way and two way doors

- A **two way door** can be reversed cheaply if it turns out wrong: a library inside one service, a setting, a choice behind an interface the team owns. It can be decided quickly, by the team that lives with it, and revisited.
- A **one way door** is costly or impossible to reverse once other work builds on it: a data store that holds the system of record, a public interface others depend on, a supplier contract with a long term, a platform the whole estate runs on, a data format written to long term storage. It needs more evidence and a wider review.

Most choices sit between the two. Say where each option sits and why.

## What makes a choice hard to reverse

Ask of each option:

- How much data would have to move, and in what format would it be?
- Who outside the team depends on it, and would they have to change?
- What contract, licence or certification ties the organisation to it, and for how long?
- What skills would the team have to build, and lose, to change it?
- Could it sit behind an interface the team owns, so that a later change touches one place?

## What a one way door needs

- Evidence for every claim the recommendation rests on, with its source.
- A proof of concept or a trial when an important claim cannot be sourced.
- The exit: what leaving would take, and roughly what it would cost, with any figure the inputs do not give marked as needing a check.
- A review by the people the brief names as approvers of the architecture, named in the record's Decision field as who decides.

## Making a door two way

When an option is a one way door only because of how it is built in, say what would make it cheaper to reverse, such as an interface in front of it or data kept in an open format, and what that costs. The person who decides weighs the two.
