# Trust Boundary

英語の正本: [../TRUST_BOUNDARY.md](../TRUST_BOUNDARY.md)

この日本語版は、Cortex をローカル評価するときの trust posture を日本語で読むためのミラーです。差分が出た場合は英語版を正本とします。

この文書が答えるのは、次の 4 つだけです。

- Cortex が何を実行するか
- Cortex が何を保存するか
- 何がローカルに留まるか
- Cortex 自身は何を upload しないか

脆弱性の報告や release controls については [../../SECURITY.ja.md](../../SECURITY.ja.md) を見てください。trusted / untrusted baseline の推奨設定は [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)、official pack review の意味と local/private pack の境界は [PACK_POLICY.md](PACK_POLICY.md) にあります。

## Cortex が実行するもの

ローカルの Cortex command は、現在の workspace 内でローカルコードを実行します。

- `cortex init` はローカル設定を書き込み、`.cortex/cortex.db` を初期化します
- `cortex check` は `cortex.toml`、runtime wiring、設定済み invariant suite を読み込みます
- hook entrypoint は、正規化された runtime event を kernel stop path へ流します
- `cortex runtime install --profile <runtime>` はローカルの runtime settings と instruction files を書き込みます
- `cortex session-events --session-id <id> --json` はローカルの event history を読み出します

いちばん大きい trust boundary は invariant execution です。

- `execution_mode = "host"` は、設定された invariant test を host machine 上で直接実行します
- `execution_mode = "container"` は、設定した container engine を使って、その repository を mount した状態で invariant test を実行します
- `trust_profile = "untrusted"` と `execution_mode = "host"` の組み合わせは、policy によって block されます

Pack は第二の execution engine を足しません。既存の stop path に対して、challenge category、invariant path、tool allow/block entry、optional temporal protocol pattern を manifest で追加するだけです。pack を読み込んだ場合、Cortex はその manifest が指す invariant file を validation 時に実行します。

## Cortex が保存するもの

デフォルトでは、Cortex はリポジトリ内の `.cortex/` 配下にローカル state を書き込みます。

- `.cortex/cortex.db`
  - session
  - hook events
  - invariant results
  - challenge results
  - retry state
  - graveyard entries
  - executive memory
- `.cortex/status.json`
  - `cortex check --write-status` が書く optional check artifact
- `.cortex/artifacts/repomap/latest.json`
  - repo-map generation を有効にしたときの optional repo-map artifact

runtime install では、ローカルの runtime wiring file も書き込みます。

- Claude: `.claude/settings.json`, `.claude/CLAUDE.md`
- Gemini: `.gemini/settings.json`, `.gemini/GEMINI.md`
- OpenAI: `.codex/cortex_openai_bridge.json`, `.codex/OPENAI.md`

hook payload や invariant output に sensitive な文字列が含まれていれば、その内容もローカル state の一部になります。Cortex は `.cortex/cortex.db` から private content を自動で scrub しません。sanitized fixture を意図的に作る場合を除き、`.cortex/` は git に入れないでください。

## ローカルに留まるもの

通常のローカル enforcement path では、次の surface はそのマシンに留まります。

- `.cortex/cortex.db` に保存された hook payload
- `cortex check` の status artifact
- repo-map artifact
- `cortex runtime install` が作る runtime wiring file
- pack manifest と、ローカル repository から読み込む invariant file

`cortex session-events` は、同じローカル event data を読むための surface です。これ自体が event を publish することはありません。

## Cortex 自身が upload しないもの

ローカル enforcement path には、built-in telemetry、cloud sync、または次の自動 upload は含まれていません。

- `.cortex/cortex.db`
- `.cortex/status.json`
- repo-map artifact
- hook / session payload
- pack manifest や invariant code

特に、`cortex init`, `cortex check`, local hook entrypoint, `cortex session-events` は、Cortex が管理する artifact を Cortex-run service へ送信しません。

重要な境界:

- package install / upgrade は package manager の仕組みとして package index に接続することがあります
- container execution では configured container engine が image を pull することがあります
- install した runtime 自体は vendor と通信したり、自分の state を持ったりします

これらの network behavior は、package manager、container engine、または runtime のものであって、Cortex の telemetry path ではありません。

## Host と container

host execution は、その repository と、そこで動く invariant code を trust できる場合にだけ使ってください。

container execution は、invariant test execution にもう少し強い boundary がほしい場合に使ってください。container mode は host mode より isolation が強いですが、それでも configured local container runtime の上で、repository を container workdir に mount して動くローカル実行です。remote sandbox service ではありません。

推奨 baseline:

- trusted local repo: [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)
- untrusted repo: [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)

## Pack における reviewed の意味

`0.1` では、official pack はこの repo に同梱され、`cortex-loop/cortex-loop` から通常の release process で出る少数の manifest だけです。

official review とは、maintainer が次を一通り確認したという意味です。

- manifest 自体
- 参照している invariant file
- 必要なら temporal protocol example や helper
- [PACK_POLICY.md](PACK_POLICY.md) にある validation path と security checklist

local/private pack はサポートされていますが、Cortex はそれを reviewed 扱いしません。読み込むなら、その pack が指す invariant code を自分で trust することになります。

## Proof path

- [../../SECURITY.ja.md](../../SECURITY.ja.md)
- [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)
- [PACK_POLICY.md](PACK_POLICY.md)
- [../AGENT_EVENT_SCHEMA.md](../AGENT_EVENT_SCHEMA.md)
- [../../claude/CLAUDE.md](../../claude/CLAUDE.md)
- [../../gemini/GEMINI.md](../../gemini/GEMINI.md)
- [../../openai/OPENAI.md](../../openai/OPENAI.md)
