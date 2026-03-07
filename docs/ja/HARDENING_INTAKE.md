# `0.1` Hardening Intake

英語の正本: [../HARDENING_INTAKE.md](../HARDENING_INTAKE.md)

この日本語版は、public `0.1` hardening intake path のミラーです。差分が出た場合は英語版を正本とします。

この lane は、Cortex を trust、install、extend、理解するうえで本当に引っかかる再現可能な問題を報告するためのものです。

これは public launch-hardening process であって、private security lane ではありません。

## この intake を使う場面

次のような launch-surface problem を再現できるなら、public hardening report を開いてください。

- promoted している install / update / uninstall path が文書どおりに動かない
- install から truthful `cortex check` までの first-run path が壊れる、または分かりにくい
- repo、onboarding、launch-site copy が runtime truth や trust truth を違う形で教えている
- runtime status や caveat copy が、proof surface より強いことを言ってしまっている
- trust-boundary や pack-policy の説明が曖昧で、現実に operator hesitation を生む
- pack や runtime の onboarding path が、active doc に書かれていない hidden knowledge を必要としているように見える

GitHub issue chooser から `Hardening report` template を選んでください。

## この intake を使わないもの

- private security vulnerability
  - [../../SECURITY.ja.md](../../SECURITY.ja.md) と private advisory path を使ってください
- feature proposal
  - feature request template を使ってください
- downstream integration help や一般的な使い方の質問
  - GitHub Discussions か integration-support template を使ってください
- 再現手順のない report
  - まず case を小さくし、そのうえで hardening lane か bug lane に戻してください

## report に必要な形

役に立つ hardening report には、次を含めてください。

- 1 行の summary
- 影響を受ける launch surface
  - install
  - onboarding
  - runtime truth
  - trust boundary
  - packs / extensions
  - site copy
- 正確な再現手順
- 期待していた truthful behavior
- 実際の挙動、または混乱したポイント
- environment details
  - Cortex version
  - Python version
  - OS
  - runtime profile
  - 必要なら trust profile / execution mode
- validation output
  - `cortex --version`
  - `cortex-loop --version`
  - first-run behavior に関わるなら `cortex check` output

## Maintainer の扱い

この lane に対する maintainer triage rule は狭く保ちます。

- 再現できて launch-relevant なら、public のまま concrete fix に落とす
- 実際には security issue なら、private security lane に誘導する
- feature request や integration question なら、正しい public lane へ移す
- 再現できなければ、より小さな case を求め、証拠が出なければ close する

この lane の目的は issue 数を増やすことではありません。public launch boundary を honest で load-bearing なまま保つことです。

## 関連 surface

- [../../SUPPORT.ja.md](../../SUPPORT.ja.md)
- [ALPHA_TESTER_ONBOARDING.md](ALPHA_TESTER_ONBOARDING.md)
- [../LAUNCH_SITE_COPY.md](../LAUNCH_SITE_COPY.md)
- [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)
- [PACK_POLICY.md](PACK_POLICY.md)
