# 日本語ドキュメント案内

英語の正本: [../README.md](../README.md)

このディレクトリは、Cortex の主要なユーザー向けドキュメントを日本語でたどれるようにしたミラーです。翻訳と英語版に差分がある場合は、英語版を正本とします。

## 現在の runtime / product-proof truth

- Phase 8 は `blocked` のままです。
- Phase 9 は `landed` ですが、到達したのは earned-positive ではなく truthful-withheld endpoint です。
- Cortex は truthful completion boundary には強い一方、repo は raw model に対する net-positive product claim をまだ earned していません。
- Claude は現行でいちばん強い truthful-stop lane です。
- Gemini は easy-task lane で route-valid ですが、strict close はまだ mixed です。
- OpenAI assisted には current row-capturable shared-harness pair がありますが、今も supplemental-only で native OpenAI truth の代替にはなりません。
- native OpenAI は current product-proof weight に対して blocked / non-row-capturable のままです。

この repo state は、enforcement-layer line における final archival v1 reference point でもあります。

## まず読む順番

Cortex が答えようとしている問いはひとつだけです。

エージェントが「終わりました」と言ったとき、システムはそれを信じてよいのか。

新しく入ってきた人がまず読むなら、この順番が最短です。

1. [OVERVIEW.md](OVERVIEW.md)
2. [START_HERE.md](START_HERE.md)
3. [INSTALL.md](INSTALL.md)
4. [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)
5. [ADAPTERS.md](ADAPTERS.md)
6. [ALPHA_TESTER_ONBOARDING.md](ALPHA_TESTER_ONBOARDING.md)

## 日本語で読める主要ドキュメント

| Path | 役割 |
| --- | --- |
| [OVERVIEW.md](OVERVIEW.md) | Cortex が何で、何をしないかを最初に伝える入口です。 |
| [START_HERE.md](START_HERE.md) | install から truthful first `cortex check` までの最短導線です。 |
| [INSTALL.md](INSTALL.md) | install authority、更新・削除コマンド、公開 package の事実、live proof をまとめた面です。 |
| [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md) | Cortex が何を実行し、何を保存し、何を自動では upload しないかを説明します。 |
| [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md) | trusted / untrusted baseline の設定値を短く整理した companion doc です。 |
| [ADAPTERS.md](ADAPTERS.md) | runtime status と watchlist をユーザー向けにまとめた reference です。 |
| [ALPHA_TESTER_ONBOARDING.md](ALPHA_TESTER_ONBOARDING.md) | 初期評価者向けに、install から first check までをもう少し丁寧に案内します。 |
| [HARDENING_INTAKE.md](HARDENING_INTAKE.md) | public `0.1` hardening report の入口です。 |
| [PACK_POLICY.md](PACK_POLICY.md) | `0.1` pack policy、official review の意味、pack author path をまとめます。 |
| [SUPPORT.md](SUPPORT.md) | public support と issue routing の案内です。 |
| [SECURITY.md](SECURITY.md) | private security reporting と release controls の案内です。 |

## 英語のまま参照する深い資料

次の面は、いまのところ英語を正本として維持します。

- [../ADAPTER_VALIDATION.md](../ADAPTER_VALIDATION.md) — shared release contract と readiness ledger
- [../../ARCHITECTURE.md](../../ARCHITECTURE.md) — architecture overview と boundary map
- [../../MISSION.md](../../MISSION.md) — product mission と engineering doctrine
- [../../SOUL.md](../../SOUL.md) / [../../SOUL_ADDENDUM.md](../../SOUL_ADDENDUM.md) — stop path がなぜ product なのか、その思想的な中心

理由は単純で、proof ledger や深い maintainer doctrine まで翻訳面を広げるより、まず主要なユーザー導線を自然な日本語で安定させる方が Cortex には合っているからです。
