# Contributor development workflow

1. Read the [project overview](../../README.md), choose the owning repository and check existing issues before starting.
2. Fork and branch from current `main`. Keep documentation and code changes focused. Major or cross-repository changes should be discussed in the [collaboration issue](https://github.com/Hamrez95/LifeMate/issues/1260) first.
3. Pick the narrowest checks from the [stack and source map](STACK.md). Use synthetic data and follow the [independent setup](FORK_DATABASE_SETUP.md) only if the change requires a database or hosted sign-in.
4. For behavior changes, describe acceptance criteria and failure cases. Add focused tests, including access denial or post-revocation where relevant.
5. Open a PR with scope, evidence and verification gaps. This applies to documentation too. A maintainer can merge when required checks and review are clear.

A contributor PR does not imply a release. Do not apply a migration or deploy a function against a live project as a post-merge step. Follow [CONTRIBUTING.md](../../CONTRIBUTING.md) and [SECURITY.md](../../SECURITY.md) for boundaries and private reporting.
