# Security Policy

英語の正本: [SECURITY.md](SECURITY.md)

この日本語版は、脆弱性報告とリリース制御に関する主要案内のミラーです。差分が出た場合は英語版を正本とします。

## サポート対象バージョン

Cortex は現在 alpha です。security fix は、可能な範囲で最新の `main` branch と最新の公開 package line に対して適用します。

## 脆弱性の報告方法

脆弱性が疑われる内容を public issue として開かないでください。

このリポジトリの GitHub Security Advisories から、private に報告してください。

含めてほしい情報:

- 影響を受ける version / commit
- 再現手順
- 影響評価
- わかっている緩和策があればその内容

## 返答目標

- 受領確認: 48 時間以内
- 初回 triage: 5 営業日以内
- mitigation plan または fix ETA: 再現できる場合は 10 営業日以内

## 開示の進め方

- 開示のタイミングは報告者と調整します。
- 詳細な技術情報を公開する前に fix を出す場合があります。
- patch 後は、public advisory summary を release notes に追加します。

## このリポジトリの release controls

このリポジトリの public release posture では、次を前提にしています:

- canonical repo home は `github.com/cortex-loop/cortex-loop`
- `main` は protected
- merge 前に CI が必須
- linear history
- secret scanning と push protection が有効
- privileged maintainer には MFA が必須
- PyPI publish は GitHub OIDC Trusted Publishing を使う
- tag publish 時に、対応する `CHANGELOG.md` section から GitHub Release を作る

長寿命の PyPI API token を primary path として使わないでください。

launch-facing な trust posture は [docs/ja/TRUST_BOUNDARY.md](docs/ja/TRUST_BOUNDARY.md) にあります。このファイルは security reporting と release controls に集中させています。

## Security boundary と注意点

- `invariants.execution_mode = "host"` は、テストコードをそのまま host machine で動かします。trusted repository にだけ使ってください。
- untrusted codebase では `invariants.execution_mode = "container"` を使い、container runtime の boundary を確認してください。
- alpha のあいだは、すべての hook payload content を untrusted input として扱い、strict structured stop payload settings を優先してください。
