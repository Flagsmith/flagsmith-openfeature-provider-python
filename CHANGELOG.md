# Changelog

## [1.0.1](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/compare/v1.0.0...v1.0.1) (2026-12-23)


### Other

* Add Renovate with the shared preset ([#44](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/44)) ([638a856](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/638a85623665b86bd97d7b7173a3e12905fc4e69))
* remove release-please workflow ([#41](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/41)) ([eca398a](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/eca398ac3dda7976607629bfe1258b4a738ad8ee))


### Dependency Updates

* **Security:** Update the dev Python dependencies [SECURITY] ([#51](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/51)) ([6e8719d](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/6e8719ddd66fa55a80dba9eee3019d6aeb1ac731))
* **Security:** Update the runtime Python dependencies [SECURITY] ([#50](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/50)) ([74a60e1](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/74a60e1ed5be4450557860a1d6bed5050b63ad53))
* Update dependency pytest to v9 [SECURITY] ([#45](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/45)) ([3e5202f](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/3e5202f2e5bd936b33a28b57f89a3b073c6f8f5e))


### CI

* Add explicit read-only GITHUB_TOKEN permissions to workflows ([#47](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/47)) ([afd3921](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/afd3921eb231bce16f948a38f4373163f42af8fb))
* Publish from a protected environment and pin actions ([#48](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/48)) ([5549ca7](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/5549ca79d3cda974be91ba4af0bf80189e0d5d61))

## [1.0.0](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/compare/v0.2.0...v1.0.0) (2026-08-07)


### ⚠ BREAKING CHANGES

* implement experimentation tracking ([#37](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/37))

### Features

* implement experimentation tracking ([#37](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/37)) ([897350a](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/897350a3538aa036f9914a6f7ecb8b049c2cc369))


### Bug Fixes

* `FlagNotFound` not raised for non-existing features ([2a14ffa](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/2a14ffa1f1022655287cce38f88da3c3c73a198e))

## [0.2.0](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/compare/v0.1.6...v0.2.0) (2026-04-22)


### Features

* Implement Tracking API ([#35](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/35)) ([872bd8c](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/872bd8cd2512b967f0236c2547f6209d94aa5cad))


### CI

* Build and publish a wheel ([#31](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/31)) ([f5cec15](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/f5cec158975297fc81a13fe511c9512c51ea03e5))

## [0.1.6](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/compare/v0.1.5...v0.1.6) (2026-03-24)


### Bug Fixes

* Support flat attributes in the evaluation context ([#26](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/26)) ([b76a829](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/b76a82981d5b14ff3403f2213bdd7a18fe72eeaa))
* Support latest Flagsmith SDKs ([#28](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/28)) ([3396c7c](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/3396c7c5929b705d7814c2af5e03be3fdd5f2d16))


### Other

* add root CODEOWNERS ([#22](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/22)) ([e7be6fe](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/e7be6feea978110ddc3fffe61cd80882552e5c56))
* Remove amannn/action-semantic-pull-request workflow ([#25](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/25)) ([47147ec](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/47147ecc59d1a5bf902f145cc4e9d4d9080ca38b))

## [0.1.5](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/compare/v0.1.4...v0.1.5) (2025-08-21)


### CI

* add-conventional-commit-check-action ([#19](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/19)) ([f749c5b](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/f749c5ba1e269be2940cb6e63a2cc6ece0073a33))

## [0.1.4](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/compare/v0.1.3...v0.1.4) (2025-06-02)


### Bug Fixes

* revert evaluation context change ([#15](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/15)) ([5c96fb8](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/5c96fb8d3dd25d1997e008e1d2fdb9b398dd0590))

## [0.1.3](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/compare/v0.1.2...v0.1.3) (2025-06-02)


### Bug Fixes

* update provider method signatures to conform to specification ([#13](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/13)) ([385f27e](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/385f27e2cc683b27c9033f28120d8607403ad73d))

## [0.1.2](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/compare/v0.1.1...v0.1.2) (2025-06-02)


### CI

* fix pyproject.toml build information ([#9](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/9)) ([e9f633c](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/e9f633c66ac74bf2152b780c85bd58049116e566))

## [0.1.1](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/compare/v0.1.0...v0.1.1) (2025-05-30)


### Other

* readme improvements ([#4](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/4)) ([5175f1d](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/5175f1d7762297cbe424b15639d27d84fe75e819))
* update release please config ([#7](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/7)) ([be06cc1](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/be06cc1edc66581d60bfb42161596f49512270bd))


### Dependency Updates

* update stale dependencies and loosen requirements ([#5](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/5)) ([720e720](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/720e720a54a48cf17055b7859e8945786d016a41))


### CI

* add release please ([#2](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/issues/2)) ([ef5de7b](https://github.com/Flagsmith/flagsmith-openfeature-provider-python/commit/ef5de7bce3db865b3d23bceb62ba75b61e6eebd8))
