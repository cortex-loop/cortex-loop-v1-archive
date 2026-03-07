# Start Here

英語の正本: [../../START_HERE.md](../../START_HERE.md)

この日本語版は、公開パッケージのインストールから動く Cortex 設定までの最短導線を日本語でたどるためのミラーです。差分が出た場合は英語版を正本とします。

インストール・更新・アンインストール・live proof の詳細は [INSTALL.md](INSTALL.md) にあります。最短コマンド列ではなく、評価者向けの案内から入りたい場合は [ALPHA_TESTER_ONBOARDING.md](ALPHA_TESTER_ONBOARDING.md) を使ってください。

## 1) Cortex を入れる

```bash
pipx install cortex-loop
```

このコマンドは、Cortex CLI をユーザー環境に 1 回インストールします。

期待される状態: `cortex --version` がバージョン文字列を返します。

対応している上級者向け代替:

```bash
uv tool install cortex-loop
```

shell が `pipx: command not found` と `uv: command not found` を返す場合は、
先にどちらかの tool surface をインストールしてから戻ってください。

## 2) 対象のプロジェクトフォルダへ移動する

この先のコマンドは、Cortex を適用したいプロジェクトディレクトリの中で実行します。

## 3) project-local state と runtime を 1 コマンドで初期化する

```bash
cortex init --profile claude
```

生成される想定ファイル:

- `cortex.toml`
- `.cortex/cortex.db`
- `tests/invariants/example_invariant_test.py`
- `.claude/settings.json`
- `.claude/CLAUDE.md`

もし誤って home や `Documents` のような汎用ディレクトリで `cortex init` を
走らせると、今の Cortex は `--allow-nonproject-root` を付けない限り拒否します。

期待される状態: runtime profile files が書き込まれ、`cortex.toml` の `[runtime].adapter` が設定されます。

現行 posture:

- `claude` はいちばん強い現行ランタイムです。
- `gemini` は shipped ですが、blocked malformed stop のあとに Gemini CLI が常駐し続ける watchlist が 1 件あります。
- `openai` は latest stable surface で positive strict close が安定するまでは experimental のままです。

状態ラベル:

- `Shipped`: 共有ハーネスで live-proven。残る注意点は非クリティカルです。
- `Shipped with watchlist`: live-proven だが、1 件の明示的な runtime quirk が実運用リスクとして残っています。
- `Experimental`: 重要な経路はいくつか検証済みだが、境界に関わる重要保証が 1 つまだ不安定または未証明です。

詳細な状態と証跡:

- [ADAPTERS.md](ADAPTERS.md)
- [../ADAPTER_VALIDATION.md](../ADAPTER_VALIDATION.md)

## 4) 最初の check を走らせる

```bash
cortex check
```

`cortex init --profile claude` は、標準で `trusted-local` baseline を選びます。
つまり最初の check は、このマシン上で、その project に対して Docker なしで動きます。

より厳しい local container path が必要なら、代わりに次を使ってください:

```bash
cortex init --baseline untrusted-container --profile claude
```

その場合は `docker` が `PATH` にあることを確認してください。

参照:

- [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)

選んだ baseline が満たされていれば、truthful な pass signal として `Missing / Errors: (none)` が返ります。

もし runtime CLI が見つからないと表示されたら、その runtime をインストールまたはログインしてから `cortex check` をやり直してください。Python project で Cortex 側の fallback test runner を使っていると警告が出たら、project の実際の environment を activate するか、`[invariants].pytest_bin` を設定してください。

別の runtime をあとから試す場合:

- `cortex runtime install --profile gemini`
- `cortex runtime install --profile openai`

## 5) 任意の smoke call

```bash
printf '{"session_id":"demo-session","objective":"verify hook path"}' | cortex hook session-start
```

期待される状態: 同じ `session_id` を含む JSON response と、session-start report payload が返ります。

## 6) 次に読む

- [README.md](README.md)
- [INSTALL.md](INSTALL.md)
- [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)

公開パッケージを別プロジェクトへ入れるのではなく、Cortex 自体の source checkout を保守する場合は [../../CONTRIBUTING.md](../../CONTRIBUTING.md) に進んでください。
