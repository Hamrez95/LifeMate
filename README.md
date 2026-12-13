# LifeMate

**Care coordination for families, with sharing the person can control.**

If you’ve ever tried to help a parent keep track of their medication from another city, you know why one shared dashboard isn’t enough. They need a plan and a place to record what happened. You need enough context to help, without seeing their whole health record.

[معرفی فارسی](docs/README.fa.md) · [🎨 Visual tour](docs/design/visual-tour.md) · [🛠 Project guide](docs/README.md) · [🤝 Start contributing](https://github.com/Hamrez95/LifeMate/issues/1260)

[![LifeMate visual tour: WellMate medication planning and CareMate sharing mockups, beside Persian and English CocoonMate test screens](docs/design/showcase/lifemate-cover.webp)](docs/design/visual-tour.md)

*From left: WellMate and CareMate product mockups and CocoonMate Flutter test screens. Select the image to see the source for each.*

**Project status:** development is paused and the source is available for technical review and contributions. This is not a public healthcare service. There is no shared maintainer backend, public staff login, supported app download, or claim of clinical validation.

## What makes the project worth exploring

- **Care across two perspectives.** WellMate is the person's workspace. CareMate is for the person helping, with explicitly granted access. The source models invitation, consent and revocation as separate actions, not just screens.
- **Useful when connectivity is unreliable.** The shared mobile libraries separate bounded offline data, reminders and queued writes from the canonical server state. Read the [offline design](docs/architecture/offline-first-local-health-store.md) and [mutation outbox](docs/architecture/offline-first-mutation-outbox.md) before extending it.
- **Care and operations are separate.** A healthcare API serves the mobile apps. The staff frontend uses a separate Admin API with its own roles and checks. The public website uses neither API.

⭐ If this is a project you’d like to come back to, **Star** it at the top of the repository. It saves LifeMate to your GitHub stars and helps more people find it.

## What you can explore today

| Area | What is in the source | Status |
| --- | --- | --- |
| [WellMate](wellmate/) | Treatment plans, medication schedules, calendar, reminders and adherence flows | Implemented in source; public end-to-end operation is unverified |
| [CareMate](caremate/) | Caregiver invitations, consent, relationship views and scoped access | Implemented in source; public end-to-end operation is unverified |
| [Women Health](docs/features/WOMEN_CALENDAR_MVP.md) | Cycle tracking in WellMate and selected, deliberately shared CareMate views | Partial implementation |
| [CocoonMate](cocoonmate/) | Pregnancy calendar, tracking and scoped access; reusable Flutter module | Partial implementation; postpartum and infant care are future scope |
| [FitMate](lifemate/) | Reserved shell entry for a coaching product | Concept, not an available feature |
| [Command Center](https://github.com/Hamrez95/lifemate-admin) | Staff routes for users, commerce and operations over the Admin API | Partial implementation; no public staff access |

## Pick a repository

![Project map: Core contains the mobile apps and APIs; Command Center is the staff web client; the bilingual website stands alone](docs/design/lifemate-project-map.svg)

| Repository | What you will find | First step |
| --- | --- | --- |
| **LifeMate Core** (this repo) | Flutter apps, shared packages, Deno APIs, PostgreSQL migrations and .NET reference code | [Source map and test paths](docs/development/STACK.md) |
| [LifeMate Command Center](https://github.com/Hamrez95/lifemate-admin) | Next.js staff frontend, UI contracts and synthetic browser tests | [Admin setup](https://github.com/Hamrez95/lifemate-admin#readme) |
| [LifeMate website](https://github.com/Hamrez95/lifemate-web) | Bilingual static project website; no Supabase, SMS or login | [Website setup](https://github.com/Hamrez95/lifemate-web#readme) |

## Start locally

| I want to… | Start here |
| --- | --- |
| Read how the system fits together | [Architecture and data boundaries](docs/README.md#architecture-and-data) |
| Change a Flutter feature | Use **Flutter 3.44.0**. From the target app, run `flutter pub get`, `flutter analyze` and `flutter test`. See [the app checks](.github/workflows/flutter.yml) or [shell checks](.github/workflows/lifemate-shell.yml). |
| Change an Edge API | Use **Deno 2.9.4**. In the relevant function folder, start with `deno task check` and `deno task test`. Keep database-backed tests isolated. |
| Review schema or test a migration | Use disposable **PostgreSQL 17**; CI uses **17.6** for schema verification. Follow the [database setup guide](docs/development/FORK_DATABASE_SETUP.md). |
| Work on the .NET reference | Use the **.NET 10** SDK and the [reference backend checks](.github/workflows/backend-dotnet.yml). It is not the current mobile API. |

The [full stack reference](docs/development/STACK.md) lists version sources, packages and verification paths. Work with synthetic records. End-to-end sign-in or real SMS requires isolated services that you configure yourself; neither is needed for routine contributions. Passing a local check is not evidence that a feature is deployed.

## Make a first contribution

1. Pick a small, testable improvement: clearer setup instructions, a focused UI fix, or a regression test with synthetic fixtures.
2. Check the [collaboration issue](https://github.com/Hamrez95/LifeMate/issues/1260) and existing issues. Discuss a larger or cross-repository change first.
3. Fork the relevant repo, branch from `main`, and open a focused PR with the checks you ran and anything you could not verify.

AI agents should begin at [AI_HANDOFF.md](AI_HANDOFF.md) and follow [AGENTS.md](AGENTS.md). Use [SECURITY.md](SECURITY.md) for private security or privacy reporting. See [project origin and credits](CONTRIBUTORS.md) and the [contribution guide](CONTRIBUTING.md) for reuse and attribution; no project-wide open-source license is identified here.
