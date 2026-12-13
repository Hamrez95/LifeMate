# LifeMate shared mobile core

This package holds the protected local health projection, pending local mutations and mobile execution primitives. The server stays canonical. The package is not a mirror of the database or a second API.

Read [the offline store design](../../docs/architecture/offline-first-local-health-store.md), [outbox design](../../docs/architecture/offline-first-mutation-outbox.md) and [package CI](../../.github/workflows/lifemate-core.yml). Use synthetic records and verify environment, Account and Person boundaries when changing local persistence. Never move a pending write to a different account context after a retry.

From this directory with Flutter **3.44.0**, run `flutter pub get` and `flutter test` as a starting point.
