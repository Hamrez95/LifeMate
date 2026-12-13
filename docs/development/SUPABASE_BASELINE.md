# Supabase boundary and contributor setup

There is no shared maintainer database or hosted sign-in for contributors. You can inspect source and run targeted checks without a Supabase or SMS account. Set up [your own isolated database and services](FORK_DATABASE_SETUP.md) only when a test needs them.

## Intended runtime boundary

- Supabase Auth issues the mobile session. The [Healthcare Edge API](../../supabase/functions/lifemate-api/) validates sessions and mediates health-data access.
- The [Admin Edge API](../../supabase/functions/lifemate-admin-api/) is separate; staff authorization is not a shortcut to healthcare access.
- [Ordered PostgreSQL migrations](../../supabase/migrations/) are canonical for the current business schema. Historical EF bootstraps in the [.NET reference](../../backend-dotnet/) are not the current migration owner.
- [Provider-specific infrastructure](../../supabase/infrastructure/) is separate from the portable business schema. Review each operation before configuring Auth, Storage, worker scheduling or phone delivery.

Clients may use their own environment's publishable configuration. Database URLs, private keys and provider credentials stay server-side; do not grant clients direct healthcare-table access. Use [the portability notes](../architecture/POSTGRES_PORTABILITY.md) for standalone PostgreSQL and [the fork guide](FORK_DATABASE_SETUP.md) for connected sign-in. These documents describe setup, not the status of an existing deployment.
