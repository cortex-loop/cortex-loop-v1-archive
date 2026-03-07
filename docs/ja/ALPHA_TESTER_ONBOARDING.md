# Alpha Tester Onboarding

英語の正本: [../ALPHA_TESTER_ONBOARDING.md](../ALPHA_TESTER_ONBOARDING.md)

この日本語版は、初期評価者向け onboarding packet のミラーです。差分が出た場合は英語版を正本とします。

これは second install authority ではなく、maintainer workflow でもありません。package truth、update / uninstall command、live install proof は [INSTALL.md](INSTALL.md)、いちばん短い bare command path は [START_HERE.md](START_HERE.md) を使ってください。

## この導線で目指す状態

この流れを終えると、次ができているはずです。

- PyPI から Cortex を入れている
- 1 つの project を初期化している
- 1 つの runtime profile を入れている
- truthful な validation baseline を選んでいる
- truthful な `cortex check` を 1 回走らせている

## 標準の評価経路

1. Cortex を入れる

```bash
pipx install cortex-loop
```

上級者向け代替:

```bash
uv tool install cortex-loop
```

shell が `pipx: command not found` と `uv: command not found` を返す場合は、
先にどちらかの tool surface をインストールしてから、この導線に戻ってください。

2. Cortex を適用したい project のフォルダへ移動し、初期化と Claude の wiring を 1 コマンドで行う:

```bash
cortex init --profile claude
```

3. 最初の check を走らせる:

cortex check
```

標準の local path は `trusted-local` baseline です。つまり、最初の check はこのマシン上でその project に対して動きます。

より厳しい local container path が必要なら、代わりに次を使ってください:

```bash
cortex init --baseline untrusted-container --profile claude
```

その場合は `docker` が `PATH` にあることを確認してください。

4. もし check がまだ注意を返すなら:

- runtime CLI が見つからない場合は、その runtime をインストールまたはログインしてから `cortex check` をやり直す
- Python project で Cortex 側の fallback test runner を使っていると出た場合は、project の実際の environment を activate するか、`[invariants].pytest_bin` を設定する

## Runtime choice

- `claude`: いちばん強い現行ランタイムで、標準の評価経路です
- `gemini`: 1 件の operational watchlist を伴う shipped surface です
- `openai`: positive strict close が安定するまでは experimental です

詳細な runtime status と証跡:

- [ADAPTERS.md](ADAPTERS.md)
- [../ADAPTER_VALIDATION.md](../ADAPTER_VALIDATION.md)

## 次に何をするか

最初の truthful `cortex check` のあとで、次の分岐として自然なのは:

1. runtime の非対称性を見たいなら別の runtime を試す
2. 必要なら `[packs].paths` に relevant な pack を 1 つ追加する
3. もう一度 `cortex check` を走らせる

## この導線が壊れたとき

promoted install path、first-run path、runtime truth、trust boundary、pack onboarding path が再現可能な形で壊れているなら、public hardening lane の [HARDENING_INTAKE.md](HARDENING_INTAKE.md) を使ってください。

## 参照先

- package / install truth: [INSTALL.md](INSTALL.md)
- 最短の first-run path: [START_HERE.md](START_HERE.md)
- trusted vs untrusted default: [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)
- trust boundary: [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)
- runtime truth: [ADAPTERS.md](ADAPTERS.md)
- pack policy と author path: [PACK_POLICY.md](PACK_POLICY.md)
- public `0.1` hardening intake: [HARDENING_INTAKE.md](HARDENING_INTAKE.md)
