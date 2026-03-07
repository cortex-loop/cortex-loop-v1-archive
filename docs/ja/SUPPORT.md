# Support

英語の正本: [../../SUPPORT.md](../../SUPPORT.md)

この日本語版は、公開サポート導線のミラーです。差分が出た場合は英語版を正本とします。

## 何をどこで聞くか

- 使い方や統合の相談: GitHub Discussions（推奨）
- launch hardening や first-run truth の問題: GitHub Issues の hardening report template
- 確認済みの bug: GitHub Issues の bug template
- feature proposal: GitHub Issues の feature template
- security report: `SECURITY.md` を参照してください（public issue ではなく private advisory）

問題が trust、install、最初の `cortex check` 導線、launch-site/runtime wording のずれ、pack/trust posture の分かりにくさにあり、しかも再現できる場合は hardening lane を使ってください。

## Issue を開く前に

含めてほしい情報:

- `cortex --version`
- `cortex-loop --version`
- Python version
- runtime profile
- 必要なら trust profile と execution mode
- `cortex check --root <project>` の出力
- 最小の再現手順

## Maintainer triage targets (Alpha)

- 通常 issue の triage: 5 営業日以内
- 再現可能な launch hardening report: 3 営業日以内
- 再現可能な高 severity reliability regression: 同日優先
