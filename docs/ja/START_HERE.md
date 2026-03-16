# Start Here

英語の正本: [../../START_HERE.md](../../START_HERE.md)

この日本語版は、公開パッケージのインストールから動く Cortex 設定までの最短導線を日本語でたどるためのミラーです。差分が出た場合は英語版を正本とします。

インストール・更新・アンインストール・live proof の詳細は [INSTALL.md](INSTALL.md) にあります。最短コマンド列ではなく、評価者向けの案内から入りたい場合は [ALPHA_TESTER_ONBOARDING.md](ALPHA_TESTER_ONBOARDING.md) を使ってください。

## 1) Cortex を入れる

```bash
pipx install cortex-loop
```

期待される状態: `cortex --version` がバージョン文字列を返します。

対応している上級者向け代替:

```bash
uv tool install cortex-loop
```

## 2) プロジェクト単位の state を初期化する

使いたいプロジェクトディレクトリで実行します:

```bash
cortex init
```

生成される想定ファイル:

- `cortex.toml`
- `.cortex/cortex.db`
- `tests/invariants/example_invariant_test.py`

## 3) ランタイム profile を 1 つ入れる

最初の評価では Claude Code から始めてください:

```bash
cortex runtime install --profile claude
```

他のランタイム surface:

Gemini CLI (`Shipped with watchlist`):

```bash
cortex runtime install --profile gemini
```

OpenAI Codex App Server (`Experimental`):

```bash
cortex runtime install --profile openai
```

OpenAI Codex App Server assisted (`Experimental`):

```bash
cortex runtime install --profile openai-assisted
```

期待される状態: runtime profile files が書き込まれ、`cortex.toml` の `[runtime].adapter` が設定されます。

現行 posture:

- `claude` はいちばん強い現行ランタイムです。
- `gemini` は shipped ですが、blocked malformed stop のあとに Gemini CLI が常駐し続ける watchlist が 1 件あります。
- `openai` は latest stable surface で positive strict close が安定するまでは experimental のままです。
- `openai-assisted` は OpenAI 上の現行 bounded assisted lane です。session-start context、短い kernel-owned completion preview、短い evidence-expectation line、1 回の kernel-derived corrective turn を持ちます。current shared-harness pair はありますが、proof weight は supplemental-only のままです。

現在の product-proof boundary:

- Cortex は truthful completion boundary に強いです。
- それでも repo は raw model に対する net-positive product claim をまだ truthfully withhold しています。

この導線が指している package line は、final archival v1 の `cortex-loop 0.1.0a2` です。

状態ラベル:

- `Shipped`: 共有ハーネスで live-proven。残る注意点は非クリティカルです。
- `Shipped with watchlist`: live-proven だが、1 件の明示的な runtime quirk が実運用リスクとして残っています。
- `Experimental`: 重要な経路はいくつか検証済みだが、境界に関わる重要保証が 1 つまだ不安定または未証明です。

詳細な状態と証跡:

- [ADAPTERS.md](ADAPTERS.md)
- [../ADAPTER_VALIDATION.md](../ADAPTER_VALIDATION.md)

## 4) validation baseline を選ぶ

Docker を使わない trusted なローカルリポジトリで動かす場合は、まず `pytest` を tool surface に追加します:

- `pipx inject cortex-loop pytest`
- `uv tool install --with pytest cortex-loop`

その上で `cortex.toml` の既存値を次のように切り替えます:

- `trust_profile = "untrusted"` -> `trust_profile = "trusted"`
- `execution_mode = "container"` -> `execution_mode = "host"`

untrusted または container baseline を使うなら、デフォルトのままにして `docker` が `PATH` にあることを確認してください。

参照:

- [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)

## 5) enforcement wiring を検証する

```bash
cortex check
```

選んだ baseline が満たされていれば、truthful な pass signal として `Missing / Errors: (none)` が返ります。

default の untrusted/container baseline のまま Docker を使わない場合は、container engine が使えるようになるまで `cortex check` は truthfully fail します。

## 6) 任意の smoke call

```bash
printf '{"session_id":"demo-session","objective":"verify hook path"}' | cortex hook session-start
```

期待される状態: 同じ `session_id` を含む JSON response と、session-start report payload が返ります。

## 7) 次に読む

- [README.md](README.md)
- [INSTALL.md](INSTALL.md)
- [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)

公開パッケージを別プロジェクトへ入れるのではなく、Cortex 自体の source checkout を保守する場合は [../../CONTRIBUTING.md](../../CONTRIBUTING.md) に進んでください。
