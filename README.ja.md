![cortex-loop banner](docs/assets/cortex-loop-banner.webp)

英語の正本: [README.md](README.md)

この日本語版は、主要なユーザー向け導線を日本語でたどれるようにしたミラーです。表現や更新に差が出た場合は、英語版を正本とします。

# Cortex

Cortex は、AI コーディングエージェント向けのランタイム非依存な enforcement layer です。完了報告をそのまま信じるのではなく、決定論的な `stop path` で検証し、証拠が本当にそろったときだけ "done" を成立させます。コーディングエージェントは、現実が追いつく前に完了したように見せられてしまうことがあります。Cortex はその完了主張を、システムが証明できるか、あるいは否定できるものに変えます。

Cortex が目指しているのは、いちばん楽な道がそのままベストプラクティスになることです。楽に終わらせるには、実際に作業を済ませ、証拠境界を満たし、`stop path` に正直に閉じてもらう必要があります。

`stop path` こそがプロダクトです。Cortex は planning framework でも、汎用 memory layer でも、workflow wrapper でもありません。完了主張を読みやすく、検証可能にし、ごまかしにくくするためのものです。

## ランタイムの現状

| ランタイム | install profile | 状態 | 補足 |
| --- | --- | --- | --- |
| Claude Code | `cortex runtime install --profile claude` | `Shipped` | もっとも強い現行ランタイムです。証拠境界は共有ハーネスで実証済みで、残る注意点は軽微です。 |
| Gemini CLI | `cortex runtime install --profile gemini` | `Shipped with watchlist` | 証拠境界は共有ハーネスで実証済みです。watchlist は 1 件だけで、malformed stop がブロックされたあとに Gemini CLI が常駐し続け、手動終了が必要になることがあります。 |
| OpenAI Codex App Server | `cortex runtime install --profile openai` | `Experimental` | 重要な経路はいくつか検証済みですが、positive strict close はまだ広く安心して使えるほど安定していません。 |

状態ラベルの意味:

- `Shipped`: 共有ハーネスで live-proven。残る注意点は非クリティカルです。
- `Shipped with watchlist`: live-proven だが、1 件の明示的なランタイム癖が実際の運用リスクとして残っています。
- `Experimental`: 重要な経路はいくつか検証済みだが、境界に関わる重要な保証が 1 つまだ不安定または未証明です。

詳細なランタイム証跡は [docs/ADAPTER_VALIDATION.md](docs/ADAPTER_VALIDATION.md) と、[tests/fixtures/adapter_validation/claude/PROVENANCE.json](tests/fixtures/adapter_validation/claude/PROVENANCE.json)、[tests/fixtures/adapter_validation/gemini/PROVENANCE.json](tests/fixtures/adapter_validation/gemini/PROVENANCE.json)、[tests/fixtures/adapter_validation/openai/PROVENANCE.json](tests/fixtures/adapter_validation/openai/PROVENANCE.json) にあります。

## 最短導線

公開インストールの基本経路:

```bash
pipx install cortex-loop
cortex init
cortex runtime install --profile claude
```

対応している上級者向け代替:

```bash
uv tool install cortex-loop
```

`cortex check` の前に、使うマシンとリポジトリに合った baseline を選んでください。

- Docker を使わない trusted なローカルリポジトリ:
  - `pytest` を tool surface に追加します
    - `pipx inject cortex-loop pytest`
    - `uv tool install --with pytest cortex-loop`
  - そのうえで `cortex.toml` を trusted-host baseline に切り替えます
    - 詳細は [docs/ja/SECURE_DEFAULTS.md](docs/ja/SECURE_DEFAULTS.md)
- untrusted または container baseline:
  - デフォルトのまま使い
  - `docker` が `PATH` にあることを確認します

その後で:

```bash
cortex check
```

インストール・更新・アンインストール・live proof の詳細は [docs/ja/INSTALL.md](docs/ja/INSTALL.md) にあります。評価者向けの案内は [docs/ja/ALPHA_TESTER_ONBOARDING.md](docs/ja/ALPHA_TESTER_ONBOARDING.md)、trust boundary と pack review posture は [docs/ja/TRUST_BOUNDARY.md](docs/ja/TRUST_BOUNDARY.md) と [docs/ja/PACK_POLICY.md](docs/ja/PACK_POLICY.md) にまとめています。

最初の評価は `claude` のまま始めるのがいちばん素直です。`gemini` は shipped-with-watchlist の面を確認したいときに、`openai` は experimental surface を明示的に評価したいときに使ってください。

## Cortex が強制するもの

- stop claim の正規化と strict payload handling ([tests/test_stop_contract.py](tests/test_stop_contract.py))
- active category に対する challenge coverage ([tests/test_challenges.py](tests/test_challenges.py))
- モデル出力の外側で動く invariant execution ([tests/test_invariants.py](tests/test_invariants.py))
- 決定論的な verdict policy ([tests/test_stop_policy.py](tests/test_stop_policy.py))
- session 単位の failure memory と retry control ([tests/test_retry.py](tests/test_retry.py), [tests/test_graveyard.py](tests/test_graveyard.py))

## Cortex がやらないこと

- 汎用の multi-agent framework ではありません
- summary を信じるだけの prompt theater ではありません
- planning や project management を主目的にした workflow layer でもありません

## 次に読む

1. [START_HERE.ja.md](START_HERE.ja.md)
2. [docs/ja/INSTALL.md](docs/ja/INSTALL.md)
3. [docs/ja/TRUST_BOUNDARY.md](docs/ja/TRUST_BOUNDARY.md)
4. [docs/ja/README.md](docs/ja/README.md)
5. [SUPPORT.ja.md](SUPPORT.ja.md)

## リポジトリの境界

- プロダクトの中核コードは `cortex/`, `cortex_ops_cli/`, `cortex_repomap/`, runtime profile templates, core tests にあります。
- extension manifest は `packs/` にあります。このリポジトリの pack validation suite は `tests/packs/` にあります。
- `eval/` は内部・履歴用の validation lane です。下流ユーザー向け interface でも、プロダクト設計 authority でもありません。
- `docs/archive/` と `_governance_archive/` は履歴用の文脈であり、現在の authority ではありません。

v0.1 は引き続き kernel-first です。1 つの hardened kernel、少数の pack surface、そして capture-backed test を持つ runtime adapters を中心に保っています。
