# CocoonMate standalone host

This Flutter app hosts the reusable [CocoonMate module](../packages/cocoonmate_module/) on its own. It uses the shared LifeMate client and does not own another account, patient profile or database. The source covers parts of pregnancy tracking; it does not establish a released, clinically validated product or complete postpartum and infant care.

## A look at the interface

<img src="../packages/cocoonmate_module/test/goldens/cocoon_week_detail_en_390x844.png" alt="English pregnancy week detail on a synthetic test device" width="300">

*CocoonMate Flutter test screen. This screenshot comes from the module’s [golden tests](../packages/cocoonmate_module/test/goldens/).* [Back to the visual tour](../docs/design/visual-tour.md).

## Find the code

| Look here | For |
| --- | --- |
| [`lib/app/`](lib/app/) | Standalone app shell and integration |
| [`test/`](test/) | Host-level tests |
| [Module source](../packages/cocoonmate_module/) and [Healthcare API](../supabase/functions/lifemate-api/) | Pregnancy UI, routes and data contracts |
| [Domain boundaries](../docs/architecture/cocoonmate-domain-boundaries.md) and [authorization](../docs/architecture/cocoonmate-pregnancy-authorization.md) | Ownership, data scopes and privacy expectations |

From here with Flutter **3.44.0**, run `flutter pub get` and `flutter test`. Use the [module and host checks](../.github/workflows/cocoon-module-host.yml) for broader verification. Keep machine-specific Android configuration local and use synthetic records. Do not attach real medical images, clinical recommendations or test account details to a PR.

[Project overview](../README.md) · [Contributing](../CONTRIBUTING.md)
