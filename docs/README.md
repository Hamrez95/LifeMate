# LifeMate documentation

Use this index to find the current entry point. Many product, release and operations notes preserve the reasoning and evidence from a particular iteration. They are useful history, not proof of current deployment, completed gates or supported features.

[🎨 Visual tour](design/visual-tour.md) · [🧭 Project overview](../README.md) · [🤝 First contribution](../CONTRIBUTING.md)

[![LifeMate project map showing mobile and APIs, Command Center, and the standalone website](design/lifemate-project-map.svg)](../README.md#pick-a-repository)

## Start here

| Task | Read next |
| --- | --- |
| Understand the purpose and find the right repo | [Project overview](../README.md) · [معرفی فارسی](README.fa.md) |
| Set up a clean development environment | [Stack and source map](development/STACK.md) · [Independent database and SMS setup](development/FORK_DATABASE_SETUP.md) |
| Make a contribution | [Contribution workflow](../CONTRIBUTING.md) · [Agent handoff](../AI_HANDOFF.md) · [Repository rules](../AGENTS.md) |
| Report a vulnerability or privacy incident | [Private reporting guidance](../SECURITY.md) |

## Architecture and data

- [Ecosystem and data model](architecture/ecosystem-data-model.md): how mobile, APIs, products and data fit together.
- [Account and Person](architecture/identity-person-model.md) and [access control](architecture/access-control.md): distinguish who signs in, whose data is involved and who has permission to see it.
- [Data boundaries](architecture/data-boundaries.md) and [consent model](privacy/consent-model.md): scopes and trust boundaries, including caregiver permissions.
- [Offline health store](architecture/offline-first-local-health-store.md), [mutation outbox](architecture/offline-first-mutation-outbox.md) and [local reminders](architecture/offline-first-reminder-scheduler.md): device-side design, retries and synchronization tradeoffs.
- [Command Center architecture](architecture/admin-command-center.md): staff frontend and Admin API boundary.
- [PostgreSQL portability](architecture/POSTGRES_PORTABILITY.md): canonical schema versus provider-specific infrastructure.

## Product and interface decisions

- [Original beta scope](product/BETA_SCOPE.md): the patient/caregiver loop the project was designed to test, not a current release announcement.
- [Women Health MVP](features/WOMEN_CALENDAR_MVP.md) and [CocoonMate boundaries](architecture/cocoonmate-domain-boundaries.md): implemented paths and product boundaries.
- [Shell navigation](lifemate-shell/NAVIGATION_ARCHITECTURE.md) and [UI references](ui/): interface decisions for ongoing work.
- [Design notes](design/): visual language, onboarding references and design handoffs. Some are proposed designs rather than shipped behavior.

## Testing, operations and archives

[QA notes](qa/), [release records](release/), [migration notes](migrations/), [operations](operations/), [security design](security/) and [compliance notes](compliance/) are topic-specific references. Review date, scope and linked code before applying an old instruction. Release and production runbooks are not required for a normal fork.

[August 2026 status snapshot](development/CURRENT_STATUS.md) and the [early care-relationships PR plan](development/NEXT_PR.md) remain for historical context. Use the [collaboration issue](https://github.com/Hamrez95/LifeMate/issues/1260), current issues and current code for new work.
