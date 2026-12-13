# WellMate

WellMate is LifeMate's Flutter app for the person managing their own care. The source covers treatment plans, medication schedules, reminders, adherence, a calendar, basic observations, and parts of Women Health. It also contains ways to review a caregiver relationship and the access it is allowed. A source feature is not a public release or a substitute for clinical advice.

## A look at the interface

<img src="https://raw.githubusercontent.com/Hamrez95/lifemate-web/main/assets/media/wellmate-health.jpg" alt="WellMate product concept with a treatment plan, a calendar and a mint companion" width="300">

*WellMate design mockup. See the software paths below for what exists in Flutter.* [Back to the visual tour](../docs/design/visual-tour.md).

## Find the code

| Look here | For |
| --- | --- |
| [`lib/screens/`](lib/screens/) | Home, treatment, calendar, profile and Women Health screens |
| [`lib/providers/`](lib/providers/) and [`lib/services/`](lib/services/) | State and device/application services |
| [`test/`](test/) | Focused widget, localization, treatment and calendar regressions |
| [Shared client](../packages/lifemate_client/) and [offline foundation](../packages/lifemate_core/) | Typed Healthcare API and bounded local state |

From this directory, with Flutter **3.44.0** as in [mobile CI](../.github/workflows/flutter.yml):

```sh
flutter pub get
flutter analyze
flutter test
```

Source review and local tests use no real patient record. Interactive sign-in needs your own [isolated backend](../docs/development/FORK_DATABASE_SETUP.md); keep SMS off by default. Write through the Healthcare API rather than adding direct mobile reads or writes against health tables. For a change to caregiver sharing or offline writes, review the [consent model](../docs/privacy/consent-model.md) and [outbox design](../docs/architecture/offline-first-mutation-outbox.md).

[Project overview](../README.md) · [Contributing](../CONTRIBUTING.md)
