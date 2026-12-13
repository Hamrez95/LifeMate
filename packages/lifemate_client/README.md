# LifeMate shared client

Provides the typed HTTP client, session and configuration adapters, and shared app contracts used by the Flutter products. See [the public Dart entry point](lib/lifemate_client.dart) and [contract tests](test/). This package does not own privileged credentials, UI routes, or the database schema.

From this directory, use Flutter **3.44.0**, run `flutter pub get`, then `flutter test`. Use synthetic API responses. If changing a shared contract, check its server route and the relevant consumer; don't let retries, offline storage or a new caller bypass authorization or Person scoping.

[Core stack and source map](../../docs/development/STACK.md) · [Independent setup](../../docs/development/FORK_DATABASE_SETUP.md)
