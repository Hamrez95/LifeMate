# LifeMate .NET backend reference

An ASP.NET Core modular monolith targeting **.NET 10** with EF Core and PostgreSQL. This directory preserves the domain/reference implementation and its tests. The active mobile Healthcare API is the [Deno Edge function](../supabase/functions/lifemate-api/); do not point new mobile features at this reference service.

| Project | Role |
| --- | --- |
| [Domain](src/LifeMate.Domain/) | Domain models and exceptions |
| [Application](src/LifeMate.Application/) | Use cases and interfaces |
| [Infrastructure](src/LifeMate.Infrastructure/) | EF Core persistence and adapters |
| [API](src/LifeMate.Api/) | Reference HTTP endpoints, JWT authentication and dependency registration |
| [Tests](tests/) | Unit and disposable-PostgreSQL integration coverage |

## Verify locally

From the repository root, with the .NET 10 SDK:

```sh
dotnet restore backend-dotnet/LifeMate.sln
dotnet build backend-dotnet/LifeMate.sln --configuration Release --no-restore
dotnet test backend-dotnet/tests/LifeMate.UnitTests/LifeMate.UnitTests.csproj --configuration Release --no-build
```

Follow [the integration workflow](../.github/workflows/backend-dotnet.yml) for its disposable PostgreSQL 17 service, integration connection and EF snapshot checks. The [local Compose example](docker-compose.yml) binds its database to loopback; use it only in an isolated setup. The integration harness uses test-only authentication, not a way to bypass authentication in the running API. Live Supabase, real records, SMS and paid services are not required for these checks.

## Schema ownership

The EF migrations here are historical reference bootstraps. **Do not add production EF migrations here.** Current business-schema changes belong in [`supabase/migrations/`](../supabase/migrations/), checked with the [independent database workflow](../docs/development/FORK_DATABASE_SETUP.md). Do not apply a reference database or its settings to production.

[Project overview](../README.md) · [Stack and source map](../docs/development/STACK.md) · [Contributing](../CONTRIBUTING.md)
