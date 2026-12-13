# LifeMate AI and contributor handoff

This file is the entry point for coding agents and new contributors. Treat the checked-out source, current `main`, open issues and CI as authoritative. This repository is a development project. Do not describe it as a verified production service or clinically validated product.

## First steps

1. Read [`AGENTS.md`](AGENTS.md) and [`SECURITY.md`](SECURITY.md).
2. Read [the project overview](README.md), [documentation index](docs/README.md) and [stack and source map](docs/development/STACK.md). Follow [CONTRIBUTING.md](CONTRIBUTING.md) before proposing a change.
3. Check the target issue, current branch and working tree. Search recent commits and open PRs for the same work before editing.
4. For a cross-cutting change, inspect the relevant workflow and contracts before implementation. Use the repository's focused test commands and report exactly what ran.
5. Re-read the exact diff, check for sensitive data, and summarize changed files, behavior, validation and unresolved risks in the PR.

## Where to start for a task

- **Mobile behavior:** find the feature in the relevant Flutter app, then locate the shared client contract and targeted tests. Do not configure cloud services for UI-only work.
- **Healthcare or staff API:** start at the function entrypoint and its `deno.json`. Check the closest authorization, contract and integration tests before changing behavior. Treat the two APIs as separate trust boundaries.
- **Schema:** start at the [fork database guide](docs/development/FORK_DATABASE_SETUP.md) and [schema workflow](.github/workflows/schema.yml); never use a real dump.
- **Phone OTP:** read the [delivery runbook](docs/operations/KAVENEGAR_OTP_RUNBOOK.md) and run the offline adapter tests. Keep real SMS disabled by default.
- **Docs, website, or Command Center front end:** start with the target repository's `README.md` and `AGENTS.md`. Describe what can be verified without credentials before asking for anything else.

## Repository map

| Area | Purpose and ownership |
| --- | --- |
| `wellmate/`, `caremate/`, `cocoonmate/`, `lifemate/` | Flutter products and the mobile shell |
| `packages/` | Shared mobile clients, UI, domain and offline execution primitives |
| `supabase/functions/lifemate-api/` | Current healthcare API runtime |
| `supabase/functions/lifemate-admin-api/` | Separate staff API for Command Center |
| `supabase/migrations/` | Canonical forward business-schema migrations |
| `supabase/infrastructure/` | Supabase-specific Auth and Storage operations |
| `backend-dotnet/` | Domain/reference implementation and tests, not the current mobile runtime |
| `backend/` | Deprecated Dart/Shelf demo. Do not extend or deploy it. |
| `lifemate-admin` repository | Separate Next.js Command Center frontend |
| `lifemate-web` repository | Public project website |

## Architecture and data boundaries

- An Account authenticates. A Person is the human whose data is processed. Keep these identities distinct.
- Mobile healthcare access goes through the reviewed healthcare API. Do not add direct client access to healthcare tables or privileged credentials.
- Caregiver relationships, consent, data scopes, subscription entitlements and staff capabilities are separate authorization concepts.
- Healthcare and Admin APIs have separate trust boundaries and database roles. Admin staff do not gain health access through Founder or Super Admin roles.
- New production business schema changes belong in `supabase/migrations/`. Do not add new EF Core production migrations or move business logic into another runtime.
- Offline health state is isolated by environment, Account and Person. Preserve pending writes through account switching, retries and storage failures.
- Keep commercial analytics disabled by default and exclude health-origin data from commercial exports.

## Safe local work

A working production deployment is not a prerequisite for contributing. Start with the narrowest offline or synthetic check. For end-to-end sign-in, provision your own isolated development project and test accounts; keep real SMS off unless provider delivery is the subject of the test. Do not bypass sign-in, MFA, or authorization to make a local demo work. Release jobs are not contributor smoke tests and should not be run to verify a fork.

Use synthetic records and disposable services. Do not connect agent tools to production databases or accounts. Keep `.env` files, URLs containing credentials, tokens, private keys, OTPs, real identity details, health records and production screenshots out of prompts, logs, tests, commits and PR artifacts.

Follow the pinned tool versions and commands in the relevant GitHub Actions workflow. Typical checks are documented in [`AGENTS.md`](AGENTS.md). Database migrations must be validated against a fresh disposable PostgreSQL instance. Do not deploy or run production migrations as part of local verification.

For files that define contracts, authorization or migrations, add or update focused tests for allowed and denied cases. Keep fixtures synthetic. Run only the checks relevant to the change, then state any checks that were not run.

## Collaboration workflow

For external work, direct contributors to the [public collaboration issue](https://github.com/Hamrez95/LifeMate/issues/1260) and have them fork the relevant public repository. Work from an up-to-date `main` on a focused branch in the fork, using the [independent setup guide](docs/development/FORK_DATABASE_SETUP.md) if needed. Open the PR against upstream; a fork is not a request for access to the maintainer’s infrastructure. Confirm the issue and dependencies, keep the patch scoped, and open a PR with a plain-language purpose, risk notes and validation evidence. Do not force-push shared history. Do not merge while required CI or review feedback is unresolved. Close completed issues as completed only after verifying the acceptance criteria. Close duplicates or deferred work separately; leave the active contributor backlog focused. Treat old branches and closed PRs as reference, not as the starting point for new work.

For sensitive findings, follow [`SECURITY.md`](SECURITY.md) and do not create a public issue with exploit details. License and reuse permissions are not granted by the presence of source code. Ask the maintainer about reuse, redistribution, commercial use and brand assets.

## Claims and status

Source code, a passing test, a successful preview deployment or a merged PR does not establish that a feature is deployed, operational against production, safe for clinical use or compliant with a regulation. Verify live state separately and describe the evidence and date. The project is paused and open to responsible technical review and collaboration discussions.
