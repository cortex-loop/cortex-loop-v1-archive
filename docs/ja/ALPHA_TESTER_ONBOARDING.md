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

2. project を初期化する:

```bash
cortex init
```

3. いちばん強い現行ランタイムから始める:

```bash
cortex runtime install --profile claude
```

4. validation baseline を選ぶ:

- Docker を使わない trusted local repository:
  - `pipx inject cortex-loop pytest`
  - `uv tool install --with pytest cortex-loop`
  - `cortex.toml` で `trust_profile = "trusted"` と `execution_mode = "host"` に切り替える
- untrusted または container baseline:
  - デフォルトのまま使う
  - `docker` が `PATH` にあることを確認する

5. check を走らせる:

```bash
cortex check
```

選んだ baseline が満たされていれば、truthful pass signal として `Missing / Errors: (none)` が返ります。

## Runtime choice

- `claude`: いちばん強い現行ランタイムで、標準の評価経路です
- `gemini`: 1 件の operational watchlist を伴う shipped surface です
- `openai`: positive strict close が安定するまでは experimental です
- `openai-assisted`: session-start context、短い kernel-owned completion preview、短い evidence-expectation line、1 回の kernel-derived corrective pass を持つ bounded assisted OpenAI lane です。current shared-harness pair はありますが、いまも supplemental-only です

詳細な runtime status と証跡:

- [ADAPTERS.md](ADAPTERS.md)
- [../ADAPTER_VALIDATION.md](../ADAPTER_VALIDATION.md)

現在の product-proof boundary:

- Cortex は truthful completion boundary に強いです。
- repo は raw model に対する net-positive product claim をまだ truthfully withhold しています。

この onboarding path は、frozen final v1 package line `cortex-loop 0.1.0a2` を前提にしています。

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
