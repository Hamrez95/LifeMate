# CareMate

CareMate is LifeMate's Flutter app for a person helping someone else. The source covers caregiver invitations, relationships, recipient-scoped summaries, reminders and care calendar views. Caregiver status is not permission to see an entire health record: the verified relationship and the current consent scope govern which views can be shown.

## A look at the interface

<img src="https://raw.githubusercontent.com/Hamrez95/lifemate-web/main/assets/media/caremate-family.jpg" alt="CareMate concept with shared care and schedule screens next to its companion holding a heart" width="300">

*CareMate design mockup. See the software paths below for what exists in Flutter.* [Back to the visual tour](../docs/design/visual-tour.md).

## Find the code

| Look here | For |
| --- | --- |
| [`lib/screens/`](lib/screens/) | Caregiver experience, pairing, calendar, and companion views |
| [`lib/providers/`](lib/providers/) and [`lib/services/`](lib/services/) | State, alerts and API/device integration |
| [`test/`](test/) | Person-scoped summaries, localization, accessibility and privacy contracts |
| [Shared client](../packages/lifemate_client/) and [consent model](../docs/privacy/consent-model.md) | Typed API and sharing boundaries |

From this directory, with Flutter **3.44.0** as in [mobile CI](../.github/workflows/flutter.yml):

```sh
flutter pub get
flutter analyze
flutter test
```

Use synthetic recipients and [your own test backend](../docs/development/FORK_DATABASE_SETUP.md) for connected work. When changing a shared view, verify that out-of-scope or revoked access stays denied. Do not copy patient-only fields into a caregiver summary. A green local check does not verify public deployment or real SMS.

[Project overview](../README.md) · [Contributing](../CONTRIBUTING.md)
