# Core stack, source map and local checks

This page records **repository pins and CI choices**, not the newest version of each tool. Read the linked manifest, lockfile, or workflow before changing a version. The [Admin](https://github.com/Hamrez95/lifemate-admin#readme) and [website](https://github.com/Hamrez95/lifemate-web#readme) repos own their own toolchains.

## Toolchain and dependency facts

| Part | Version or constraint | Where to verify |
| --- | --- | --- |
| Flutter mobile CI | Flutter **3.44.0** | [Flutter CI](../../.github/workflows/flutter.yml), [shell CI](../../.github/workflows/lifemate-shell.yml) |
| Dart resolution | The WellMate and shell lockfiles require **>=3.12.0 <4.0.0** and Flutter **>=3.44.0**; individual package manifests can declare broader lower bounds | [WellMate lock](../../wellmate/pubspec.lock), [shell lock](../../lifemate/pubspec.lock), [shell manifest](../../lifemate/pubspec.yaml) |
| Edge runtime checks | Deno **2.9.4**; healthcare API imports postgres.js **3.4.7** | [Edge CI](../../.github/workflows/edge-api.yml), [healthcare Deno manifest](../../supabase/functions/lifemate-api/deno.json) |
| Database | PostgreSQL major **17**; schema and Edge role-journey CI use **17.6-alpine** | [Supabase CLI config](../../supabase/config.toml), [schema CI](../../.github/workflows/schema.yml), [Edge CI](../../.github/workflows/edge-api.yml) |
| Supabase CLI | Maintainer Edge workflow pins **2.101.0**; this is a version reference, not an instruction to run that deploy | [Maintainer workflow](../../.github/workflows/main-edge-deploy.yml), [fork setup](FORK_DATABASE_SETUP.md) |
| .NET reference and EF tooling | CI selects SDK **10.0.x**; projects target **net10.0**; local `dotnet-ef` tool manifest pins **10.0.4** | [.NET CI](../../.github/workflows/backend-dotnet.yml), [API project](../../backend-dotnet/src/LifeMate.Api/LifeMate.Api.csproj), [tool manifest](../../.config/dotnet-tools.json) |
| On-device state | SQLite projection with application-layer encryption and platform secure storage | [Local-store package](../../packages/lifemate_core/), [offline architecture](../architecture/offline-first-local-health-store.md) |

## Directory ownership

| Where | What belongs there |
| --- | --- |
| [`wellmate/`](../../wellmate/), [`caremate/`](../../caremate/), [`cocoonmate/`](../../cocoonmate/), [`lifemate/`](../../lifemate/) | Person-facing app, caregiver app, pregnancy host and the broader mobile shell |
| [`packages/lifemate_client/`](../../packages/lifemate_client/), [`lifemate_core`](../../packages/lifemate_core/), [`lifemate_ui`](../../packages/lifemate_ui/), [`cocoonmate_module`](../../packages/cocoonmate_module/) | Shared API client, offline/persistence primitives, shared UI and reusable pregnancy module |
| [`supabase/functions/`](../../supabase/functions/) | Separate healthcare, staff/auth, care-management, worker, readiness, telemetry and SMS-hook entry points |
| [`supabase/migrations/`](../../supabase/migrations/) | Canonical ordered business-schema migrations |
| [`supabase/bootstrap/`](../../supabase/bootstrap/), [`infrastructure`](../../supabase/infrastructure/), [`tests`](../../supabase/tests/) | Fresh-database bootstrap, provider-specific infrastructure and database checks; not interchangeable |
| [`backend-dotnet/`](../../backend-dotnet/) · [`backend/`](../../backend/) | .NET reference and tests; separate deprecated Dart/Shelf demo. Neither is the mobile production API entry point. |
| [`tools/`](../../tools/) · [`.github/workflows/`](../../.github/workflows/) | Developer helpers, verification and separately gated maintainer operations |
| [`docs/`](../) | Architecture, product rationale, onboarding, QA, privacy and maintained links into older material |

## Match the test to the change

- **Mobile UI or domain:** run `flutter pub get`, `flutter analyze`, and the focused `flutter test` from the target app or package. If touching shared code, check the relevant consumer too.
- **Edge:** in the affected function folder start with `deno task check` and `deno task test` where the local manifest defines them. Database-backed integration tests use a disposable PostgreSQL instance; read the job before running them.
- **Schema:** run the [schema verification](../../.github/workflows/schema.yml) bootstraps and contract checks against a fresh database. Use [the fork guide](FORK_DATABASE_SETUP.md) for independently configured Auth, Storage, and SMS.
- **.NET:** start with `dotnet restore backend-dotnet/LifeMate.sln` and the [.NET workflow](../../.github/workflows/backend-dotnet.yml) for build, unit and disposable-PostgreSQL integration checks.
- **Docs or agent guidance:** verify example commands against the referenced manifests and workflows, check relative links, and keep historical statements clearly labeled. No app build or deployment is required for a documentation-only change.

Do not commit configuration filled with credentials, personal information or real health records. Preserve exact dependency versions unless the PR is intentionally changing them, and state what you did not verify.
