# Provider references

How the skill finds the cloud provider and uses the provider's reference resource.

## Finding the provider

1. Read the brief, the constraints and the ADRs for a named provider. A hosting constraint or an accepted ADR that names one settles it.
2. When one provider is named and this catalogue has its reference, load that reference only.
3. When more than one is named, ask which one this task is for, or whether options on each are wanted, and load only the references the answer names.
4. When none is named, ask the person which provider, if any, the solution will run on. Until told, give provider-neutral options in the families of `service-families.md`, and say in the reply that no provider was named and none was chosen.
5. When the named provider has no reference here, use the neutral families only, name none of its services from memory, and say so. Each figure and service name for it is a question for a person who knows that provider.

The skill never picks a provider, and has no default one. A recalled provider is written as a question for the person.

## What a reference gives

Each reference has one section per family in `service-families.md`, under the same heading, and for each family:

- the provider's services, each with what it is for, when to choose it, when not to, and its resilience scope;
- the questions to check against the provider's current documentation before a choice is final.

It also maps the provider's names for the disaster recovery strategies, the security reference architecture, the landing zone and the provider's well-architected framework to the neutral terms in the architecture glossary and the well-architected lens.

## Using a reference

- Name a service only as the reference names it, and place it in its family.
- Copy the family's questions into each option that uses the family, as checks still to make.
- A reference holds no figures. Quotas, prices and service levels change; each one the options need is marked to check against the provider's current documentation or pricing calculator.
- When the reference does not cover a service the inputs name, use the inputs' name and description, and mark it to check.
- When the inputs and the reference disagree, the inputs win, and the difference is raised as a question.
