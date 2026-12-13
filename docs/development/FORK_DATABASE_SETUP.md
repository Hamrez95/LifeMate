# Set up a LifeMate database for your fork

Use a new PostgreSQL 17 project that you own. A new hosted Supabase project provides PostgreSQL and the provider-managed Auth roles. The application schema can be recreated from source. It needs no production export, user account, existing project reference, API key, or data dump.

## Choose the smallest working environment

| Work | What you need | What you do not need |
| --- | --- | --- |
| Source, UI tests, or SMS adapter tests | The relevant pinned SDK and synthetic fixtures | Supabase account, live data, SMS account |
| Business schema and database contracts | Disposable PostgreSQL 17 with the [schema CI bootstraps](../../.github/workflows/schema.yml) | Hosted Supabase or SMS |
| Hosted API and interactive sign-in | A new Supabase project in your own organization, plus the runtime settings for the component under test | Upstream project access or a production database dump |
| Real delivery over SMS | Your own disposable Supabase Auth project, SMS-provider account, approved template, and a consenting test recipient | Upstream keys, webhook, provider balance or test users |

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

[Developer configuration examples](../../tools/lifemate.local.example.json) use placeholders. For mobile, pass these values through your private local tooling as Flutter dart-defines:

| Setting | Value |
| --- | --- |
| `SUPABASE_URL` | HTTPS project URL from your own dashboard (or loopback for purely local work) |
| `SUPABASE_PUBLISHABLE_KEY` | Publishable client key from the same project |
| `LIFEMATE_API_BASE_URL` | Your instance of the healthcare Edge function; on hosted Supabase this ends with `/functions/v1/lifemate-api` |
| `ENABLE_PHONE_OTP` | Omit or set to `false` until you have explicitly verified and opted into SMS |

Keep service-role credentials, database connection strings, signing/cryptography keys and SMS secrets on the server only. For the staff frontend, follow the [Command Center setup](https://github.com/Hamrez95/lifemate-admin#readme); its private Admin API stays separate from the mobile API.

Keep Supabase project URLs and credentials in your own environment. The example local mobile configuration uses loopback. Staff and mobile clients use their own configured public URL and publishable key. Provider-specific Auth, Edge Functions, Storage and the worker scheduler are separate runtime setup. Review files in [infrastructure](../../supabase/infrastructure/) individually before applying them. The background worker schedule requires an explicit `lifemate.worker_url` session setting that identifies your own approved worker endpoint.

A database-only or source-only review does not need a configured SMS provider. If you choose to exercise phone sign-in, use your own Supabase Auth project, your own delivery account and the [Kavenegar OTP runbook](../operations/KAVENEGAR_OTP_RUNBOOK.md). Do not use the maintainer’s hook URL, provider key, template or credits. Hosted Auth, Storage, SMS delivery and rate limits require separate environment-specific validation; passing the SQL checks does not cover them.

Check the SMS adapter without a provider account or network permissions:

```bash
cd supabase/functions/lifemate-kavenegar-sms-hook
deno task check
deno task test
```

This checks hook authentication, provider-response mapping and number normalization with synthetic fixtures. It does not configure hosted Auth or send SMS. Never enable the real flow as a prerequisite for contributing.

The checkout includes code and schema. Use the repository documentation and static website for product review. Historical builds are outside the supported onboarding path.
