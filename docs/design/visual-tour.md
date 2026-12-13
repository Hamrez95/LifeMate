# A visual tour of LifeMate

[← Project overview](../../README.md) · [معرفی فارسی](../README.fa.md) · [🤝 Start contributing](https://github.com/Hamrez95/LifeMate/issues/1260)

![LifeMate: WellMate and CareMate product mockups alongside CocoonMate Flutter test screens](showcase/lifemate-cover.webp)

LifeMate gives someone managing their care and someone helping them different views. These images show how the project has explored both sides of that relationship. **A mockup is a design reference; a test screenshot shows code running with synthetic fixtures. Neither is a public app demo.**

## 💊 WellMate · planning your own care

The green WellMate mockup shows a treatment plan and calendar. In the source, start with the medication schedule, reminders and adherence flows.

[Open the full design mockup](https://github.com/Hamrez95/lifemate-web/blob/main/assets/media/wellmate-health.jpg) · [Explore WellMate’s Flutter source](../../wellmate/)

## 💙 CareMate · helping with permission

The blue CareMate mockup shows a caregiver’s side of the experience. It illustrates the idea of a separate care view; the code decides which information can actually be shared.

[Open the full design mockup](https://github.com/Hamrez95/lifemate-web/blob/main/assets/media/caremate-family.jpg) · [Explore CareMate’s Flutter source](../../caremate/) · [Read the consent model](../privacy/consent-model.md)

<details>
<summary>▶ Play the short sharing diagram</summary>

![Sharing in three steps: invite a caregiver, set what they can see, and revoke their access](showcase/sharing-flow.gif)

**Text equivalent:** The person invites someone to help, chooses what to share, and can revoke access later. This diagram explains the consent model; it does not record app behavior.

</details>

## 🌱 CocoonMate · pregnancy tracking

The two phone screens on the cover are real Flutter golden-test output with fictional data. They show the Persian calendar and the English week-detail screen. The module is partial; these screens don’t imply a complete postpartum or infant-care product.

[Persian calendar test image](../../packages/cocoonmate_module/test/goldens/cocoon_calendar_fa_populated_390x844.png) · [English week-detail test image](../../packages/cocoonmate_module/test/goldens/cocoon_week_detail_en_390x844.png) · [Explore CocoonMate’s Flutter host](../../cocoonmate/)

## 🖥 The other two repositories

- [Command Center](https://github.com/Hamrez95/lifemate-admin#interface-preview): inspect an RTL staff operations view captured under synthetic browser tests.
- [Bilingual website](https://github.com/Hamrez95/lifemate-web#design-preview): see how the same characters and color palette introduce the project in Persian and English.

## Image sources

- The cover combines existing artwork from the [website repository](https://github.com/Hamrez95/lifemate-web/tree/main/assets/media) and test images from the [CocoonMate module](../../packages/cocoonmate_module/test/goldens/). The original image assets are unchanged.
- The one-shot sharing diagram is a documentation illustration. [Rendering script](showcase/render-sharing.py).
- Use product artwork, design concepts or verified synthetic test views for future documentation images. Label the source and stage in the caption, add useful alt text, and keep motion optional.
