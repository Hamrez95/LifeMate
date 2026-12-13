# LifeMate mobile shell

The shell is a Flutter integration workspace for the LifeMate ecosystem. It brings Today, Circle, Profile and product entry points into one navigation surface. A route or placeholder in the shell does not mean the underlying feature is complete or available to users.

## A look at the interface

<img src="assets/design_references/living-camp-night-with-logo.jpg" alt="An illuminated village at night with a LifeMate emblem above its central lodge" width="300">

*Living Camp design reference. This concept explores the shell’s visual style; the source paths below describe the current navigation.* [Back to the visual tour](../docs/design/visual-tour.md).

## Find the code

| Path | Owns |
| --- | --- |
| [`lib/app/`](lib/app/), [`lib/shell/`](lib/shell/), [`lib/navigation/`](lib/navigation/) | App composition, shell and routing |
| [`lib/today/`](lib/today/), [`lib/circle/`](lib/circle/), [`lib/profile/`](lib/profile/) | Shell surfaces |
| [`lib/modules/`](lib/modules/) | Product entry points |
| [`test/`](test/) | Shell verification |

Use Flutter **3.44.0**. From this directory start with `flutter pub get`, `flutter analyze` and `flutter test`. For Android build preparation refer to the [shell CI](../.github/workflows/lifemate-shell.yml); a distributable build is not required for contribution.

Read the [navigation contract](../docs/lifemate-shell/NAVIGATION_ARCHITECTURE.md) before adding routes. Shared HTTP, offline state and reusable visual components belong in the [client](../packages/lifemate_client/), [core](../packages/lifemate_core/) and [UI](../packages/lifemate_ui/) packages rather than being duplicated in the shell.

[Project overview](../README.md) · [Contributing](../CONTRIBUTING.md)
