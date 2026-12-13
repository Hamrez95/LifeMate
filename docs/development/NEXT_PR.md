# Historical PR plan: care relationships

> **Archived plan.** This file records an early care-relationships proposal. It is not the next task on the current roadmap. For new work, use the [contribution guide](../../CONTRIBUTING.md) and [collaboration issue](https://github.com/Hamrez95/LifeMate/issues/1260).

## v0.2 — Care relationships

The next production-code pull request must implement:
- expiring, single-use caregiver invitations
- patient-caregiver relationships without global patient/caregiver roles
- explicit consent
- acceptance, listing, and revocation
- participant-only authorization
- audit records for every state transition
- PostgreSQL migration and snapshot consistency
- unit and integration tests for expiry, duplicate invitation, self-invite, cross-user isolation, and immediate revocation

Non-goals: medications, notifications, Flutter integration, SMS, payments, and AI.
