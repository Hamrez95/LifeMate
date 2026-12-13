# Set up a LifeMate database for your fork

Use a new PostgreSQL 17 project that you own. A new hosted Supabase project provides PostgreSQL and the provider-managed Auth roles. The application schema can be recreated from source. It needs no production export, user account, existing project reference, API key, or data dump.

## Apply the schema to a fresh Supabase project

Install the Supabase CLI and PostgreSQL 17 client tools. From the repository root, authenticate to the CLI and link your own new project:

```bash
supabase login
supabase link --project-ref YOUR_NEW_PROJECT_REF
```

Obtain the database connection from your own dashboard and make it available to `psql` in your local shell. Keep the password in your local credential store. Use a direct connection or a session pooler and SSL. The following commands intentionally separate the legacy schema bootstrap from the Supabase migration ledger:

```bash
psql "$LIFEMATE_FORK_DATABASE_URL" -X --set=ON_ERROR_STOP=1 \
  --file=supabase/bootstrap/legacy_lifemate_baseline.sql
supabase db push --dry-run --remote
supabase db push --remote
supabase migration list --linked
```

Before applying the bootstrap and push, verify that both the URL and CLI link target the same new project. Run the bootstrap before the migrations. Supabase already provides provider roles. The `test_provider_compatibility_roles.sql` bootstrap is for disposable vanilla PostgreSQL tests.

For a fresh, isolated PostgreSQL 17 verification environment, use the [schema workflow](../../.github/workflows/schema.yml). It applies both test bootstraps, runs the ordered migrations, and checks database contracts with synthetic records.

## Application runtime

Keep Supabase project URLs and credentials in your own environment. The example local mobile configuration uses loopback. Staff and mobile clients use their own configured public URL and publishable key. Provider-specific Auth, Edge Functions, Storage and the worker scheduler are separate runtime setup. Review files in [infrastructure](../../supabase/infrastructure/) individually before applying them. The background worker schedule requires an explicit `lifemate.worker_url` session setting that identifies your own approved worker endpoint.

A database-only or source-only review does not need a configured SMS provider. If you choose to exercise phone sign-in, use your own Supabase Auth project, your own delivery account and the [Kavenegar OTP runbook](../operations/KAVENEGAR_OTP_RUNBOOK.md). Do not use the maintainer’s hook URL, provider key, template or credits. Hosted Auth, Storage, SMS delivery and rate limits require separate environment-specific validation; passing the SQL checks does not cover them.

The checkout includes code and schema. Use the repository documentation and static website for product review. Historical builds are outside the supported onboarding path.
