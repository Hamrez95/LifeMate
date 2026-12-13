# LifeMate

LifeMate explores how individuals can keep track of their care and how families can help with explicit, revocable permission. Medication, treatment plans and appointments often live in separate tools. Sharing them with someone who helps can expose more information than the person intended.

**LifeMate is paused, not forgotten.** The project started in summer 2025. The public Git history available here begins in February 2026. A broader product scope, limited time and resources, and the absence of a dedicated team paused development. The work is available for technical review and conversations about responsible collaboration. It has no verified production readiness or clinical outcome claims.

## Start here

| If you want to… | Start with |
| --- | --- |
| Work on the mobile apps, APIs, or database | This repository: [contributor and agent handoff](AI_HANDOFF.md) and [isolated database setup](docs/development/FORK_DATABASE_SETUP.md) |
| Work on the staff interface | [Command Center](https://github.com/Hamrez95/lifemate-admin), with a synthetic browser test that requires no Supabase or SMS account |
| Work on the public website | [Website source](https://github.com/Hamrez95/lifemate-web), which builds locally without backend services |

There is no shared maintainer backend or hosted sign-in for contributors. Run focused local checks for your change; an app release or deployment is not part of contributing. For work that needs real authentication or SMS, configure your own isolated development services and use synthetic accounts.

## What is in this repository

| Module | Status | What to explore |
| --- | --- | --- |
| WellMate | Implemented in source | Flutter app with medication, treatment and calendar screens, backed by healthcare API routes and local reminder logic. Public end-to-end operation is unverified. |
| CareMate | Implemented in source | Flutter caregiver app, invitation and relationship flows, and authorization scoped to approved access. End-to-end operation is unverified. |
| Women Health | Partially implemented | WellMate cycle tracking and selected CareMate companion views. The API separates private observations from deliberately shared summaries. |
| CocoonMate | Partially implemented | Flutter module and pregnancy calendar, capture, measurement and authorization contracts. Postpartum and infant care remain part of the vision. |
| FitMate | Planned | The shell registers a placeholder. The coaching product is still a concept. |
| Command Center | Partially implemented | Separate Next.js staff client plus Admin API, capability checks and management read models. Production access and rollout remain unverified. |

## Architecture

```mermaid
flowchart TD
    Mobile["Flutter apps and shell"] -->|"Supabase Auth session"| Care["Healthcare Edge API"]
    Admin["Command Center (Next.js)"] -->|"Auth session and MFA"| Staff["Admin Edge API"]
    Care -->|"Scoped healthcare operations"| DB["PostgreSQL"]
    Staff -->|"Least-privilege staff role"| DB
```

- [Mobile apps and shell](lifemate/) compose [WellMate](wellmate/), [CareMate](caremate/) and [CocoonMate](cocoonmate/), with shared [client, UI and offline packages](packages/).
- [Supabase Edge Functions](supabase/functions/) provide separate Deno/TypeScript healthcare and administrative entry points. [PostgreSQL migrations](supabase/migrations/) own the forward business schema. [Auth and Storage infrastructure SQL](supabase/infrastructure/) is separate.
- [ASP.NET Core](backend-dotnet/) is a domain/reference backend with tests and historical EF migrations. [Dart/Shelf](backend/) is a deprecated demo backend.
- [Account and Person](docs/architecture/identity-person-model.md) distinguish an authenticated principal from the person whose information is processed. Relationships, consent, data scopes, subscription entitlements and administrative capabilities have distinct boundaries.

## Explore and run locally

Start with the [repository architecture](docs/architecture/ecosystem-data-model.md), then pick a module. For a credential-free visual tour, the [public website source](https://github.com/Hamrez95/lifemate-web) builds locally. The historical Android prerelease is retained for engineering reference; its APKs and compiled ZIP are no longer distributed there.

Use a disposable local environment and synthetic records. Keep live URLs, users, signing material and provider credentials out of development and testing. Networked app startup and sign-in depend on separately configured local services.

| Component | Starting point |
| --- | --- |
| Flutter 3.44.0 | From `wellmate/`, `caremate/`, `cocoonmate/` or `lifemate/`, start with `flutter pub get`, `flutter analyze` and `flutter test`. Use the [Flutter workflow](.github/workflows/flutter.yml) for the corresponding setup. |
| Deno 2.9.4 | From either `supabase/functions/lifemate-api/` or `supabase/functions/lifemate-admin-api/`, run `deno task check` and `deno task test`. Database-backed integration tests need an isolated instance. |
| PostgreSQL 17 | Follow the [schema workflow](.github/workflows/schema.yml) to apply the forward migration chain to a fresh disposable database and run contract checks. Review the [database portability notes](docs/architecture/POSTGRES_PORTABILITY.md) before configuring Auth or Storage. |
| .NET 10 SDK | Run `dotnet restore backend-dotnet/LifeMate.sln`, then build and test using the [.NET workflow](.github/workflows/backend-dotnet.yml). |
| Command Center | See the [admin repository](https://github.com/Hamrez95/lifemate-admin) for local frontend configuration and test commands. |

A complete one-command local deployment, device acceptance and public end-to-end demo are unverified. Review privacy and migrations before enabling uploads, provider integrations, or caregiver sharing. Separate an architectural or UX proposal from claims about clinical outcomes or compliance.

## Collaborate

Start at the [public collaboration issue](https://github.com/Hamrez95/LifeMate/issues/1260). For code contributions, fork the appropriate repository, use the [isolated database setup](docs/development/FORK_DATABASE_SETUP.md) when needed, and submit a focused pull request upstream. For product, healthcare, or business collaboration, use the discussion path in [the contribution guide](CONTRIBUTING.md).

AI agents and new contributors should start with the [project handoff](AI_HANDOFF.md), then read [how to contribute](CONTRIBUTING.md), [engineering rules](AGENTS.md) and [security reporting](SECURITY.md). Near-term priorities include validating isolated onboarding, reviewing consent and data boundaries with healthcare experts, and documenting testable slices for new contributors. Proposed product areas and investment conversations are exploratory.

[Project origin and credits](CONTRIBUTORS.md) · [Command Center](https://github.com/Hamrez95/lifemate-admin) · [Public website source](https://github.com/Hamrez95/lifemate-web)

No project-wide open-source license is identified at this revision. Discussions and technical review are welcome. Contact the maintainer separately about reuse, redistribution, commercial use, or use of the LifeMate brand and visual assets.
