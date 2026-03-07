# Adapter Reference

英語の正本: [../ADAPTERS.md](../ADAPTERS.md)

この日本語版は、runtime adapter boundary と shipped profile の現状を日本語で読むためのミラーです。差分が出た場合は英語版を正本とします。

`0.1` adapter claim の release contract と readiness evidence は [../ADAPTER_VALIDATION.md](../ADAPTER_VALIDATION.md) にあります。この文書は、ユーザー向けの runtime status と caveat reference を担当します。現在の状態主張の committed provenance は [../../tests/fixtures/adapter_validation/claude/PROVENANCE.json](../../tests/fixtures/adapter_validation/claude/PROVENANCE.json)、[../../tests/fixtures/adapter_validation/gemini/PROVENANCE.json](../../tests/fixtures/adapter_validation/gemini/PROVENANCE.json)、[../../tests/fixtures/adapter_validation/openai/PROVENANCE.json](../../tests/fixtures/adapter_validation/openai/PROVENANCE.json) にあります。

Kernel rule:

- `cortex/` の enforcement module は runtime-agnostic です
- runtime-specific な event / payload translation は `cortex/adapters.py` だけに属します
- adapter は stop path に入力を渡すのであって、product そのものではありません

## Runtime Summary

| Runtime | Adapter | Install profile | Status | Profile doc |
| --- | --- | --- | --- | --- |
| Generic | `cortex.adapters:GenericAdapter` | n/a | Stable | n/a |
| Claude Code | `cortex.adapters.claude:ClaudeAdapter` | `claude` | Shipped | [../../claude/CLAUDE.md](../../claude/CLAUDE.md) |
| Gemini CLI | `cortex.adapters.gemini:GeminiAdapter` | `gemini` | Shipped with watchlist | [../../gemini/GEMINI.md](../../gemini/GEMINI.md) |
| OpenAI Codex App Server | `cortex.adapters.openai:OpenAIAdapter` | `openai` | Experimental | [../../openai/OPENAI.md](../../openai/OPENAI.md) |

`cortex runtime install` が書き込むのは、上記の provider-specific adapter path です。provider submodule なしの互換 alias (`cortex.adapters:ClaudeAdapter`, `cortex.adapters:GeminiAdapter`, `cortex.adapters:OpenAIAdapter`) も読めますが、shipped profile doc は実際に `cortex runtime install` が書く path を説明します。

## Status Labels

- `Shipped`: 共有ハーネスで live-proven。残る caveat は非クリティカルで、boundary-critical ではありません。
- `Shipped with watchlist`: live-proven だが、1 件の runtime quirk が実運用リスクとして明示的に残っています。
- `Experimental`: 重要な経路はいくつか検証済みだが、boundary-critical な保証が 1 つまだ未証明または不安定です。

## GenericAdapter

Purpose:

- runtime-neutral payload の canonical pass-through adapter
- kernel behavior を runtime 非依存で検証するための proof adapter

Behavior:

- event alias を canonical kernel event name に正規化する
- plain mapping の pass-through を超える payload 変換はしない

Use when:

- runtime がすでに canonical Cortex event name と payload field を出している
- provider translation なしで kernel behavior を検証したい

## ClaudeAdapter

Purpose:

- Claude 由来の payload を canonical stop-contract field に変換する

Behavior:

- legacy stop alias（例: `cortex_stop`, `CORTEX_STOP_JSON`）を canonical `stop_fields` / `STOP_FIELDS_JSON` に map する
- 正規化後の canonical stop-path input を保つ
- runtime hook bridge schema は versioned（`claude_native_v1`, rollback `legacy_json_v0`）で、`.claude/settings.json` に pin される
- native `Stop` hook output は terminal `stuck` outcome に対して `continue=false` と `stopReason` を使い、Claude が blocked completion を再試行し続けないようにする

Use when:

- `cortex runtime install --profile claude` で入れた Claude profile wiring を使うとき

Current live status:

- Claude は現時点でいちばん強いランタイムです。実際の Claude Code run で、truthful pass と truthful failure が shared harness 上で確認できています。
- `Shipped` としているのは、残る caveat が軽微で boundary-critical ではないからです。
- Runtime caveat: 一部の Claude Code build では `SessionStart` が optional のままです。enforced boundary としては `PreToolUse`, `PostToolUse`, `Stop` に頼ってください。

## GeminiAdapter

Purpose:

- Gemini CLI hook payload（`SessionStart`, `BeforeTool`, `AfterTool`, `AfterAgent`）を canonical kernel input に変換する

Behavior:

- Gemini hook event name を kernel event に map する
- `AfterAgent.prompt_response` を canonical `stop_fields` と `last_assistant_message` に正規化する
- marker content が partial / malformed / absent のときも deterministic な fallback を保つ
- hybrid strict bridge mapping: 最初の unresolved `AfterAgent` stop failure は `decision=deny` を返し、同じ session で繰り返した unresolved failure は `continue=false` と manual-review guidance を返す
- 現在の Gemini instruction では、evidence-bearing な `challenge_coverage` object を含む 1 行の `STOP_FIELDS_JSON` を必須にしている。bare boolean や shell から出した marker だけでは strict completion claim には足りない

Use when:

- `cortex runtime install --profile gemini` で入れた Gemini profile wiring を使うとき
- default の Gemini profile context control（`model.maxSessionTurns=50`, `model.compressionThreshold=0.35`）を使うとき

Current live status:

- Gemini は live-proven な runtime surface です。ローカルの `gemini-cli 0.32.0` で、truthful pass、truthful malformed-stop rejection、truthful `stuck` failure が shared harness 上で確認できています。
- `Shipped with watchlist` のままなのは、運用上無視できない quirk が 1 つ残っているからです。blocked malformed stop のあと、Cortex は truthfully close していても Gemini CLI が常駐し続け、operator が終了させる必要があることがあります。
- この watchlist は truthful closure のあとの runtime behavior の話であって、kernel が嘘をついているとか、stop contract を緩めているという意味ではありません。

## OpenAIAdapter

Purpose:

- OpenAI / Codex App Server event を canonical kernel event に正規化する

Behavior:

- approval request を `pre_tool_use`、command completion を `post_tool_use`、`turn/completed` を `stop` に map する
- `final_text` があれば canonical `last_assistant_message` に写す
- adapter の責務は payload normalization までに留め、enforcement decision は kernel hook 側に残す
- `cortex runtime install --profile openai` が生成する `.codex/cortex_openai_bridge.json` と組み合わせて動く
- bridge run output には `enforcement_pass` と並んで、kernel stop verdict summary field（`feedback_mode`, `recommend_revert`, strategy-alignment metadata, stuck metadata）が残る

Current experimental status:

- latest-stable local `codex-cli 0.111.0` で、clean install、runtime check、truthful malformed-stop rejection、truthful `truth_gap` failure、approval-blocking caveat lane など複数の重要経路が確認できています。
- `probe-model` と `probe-approval-blocking` はともに live-proven です。mutating-workspace probe では blocked decline が観測されましたが、network-sensitive probe と destructive-git probe は hard failure ではなく `pre_tool_use_approval_not_observed` limitation gap を返しました。
- それでも `Experimental` のままなのは、latest stable surface で boundary-critical な部分が 1 つまだ不安定だからです。それが positive strict close です。
- ある run では bug が直って対象 test は pass しましたが、model が検証不能な pytest node id を challenge evidence に使ったため close には失敗しました。その guidance をさらに tighten した rerun では、terminal output や session id が出る前に timeout しました。

## Known Runtime Watchlist (Gemini)

| 症状 | 上流 | Cortex 側の緩和 | 外せる条件 |
| --- | --- | --- | --- |
| deny / system-block 後の retry phase で `AfterAgent` callback が欠け、Cortex が close したあとも malformed-stop session が常駐することがある | [Issue #18063](https://github.com/google-gemini/gemini-cli/issues/18063) | Bridge は in-session metadata fallback guard を使って repeated unresolved stop を止めるが、現行の local malformed-stop capture では blocked Stop 後に operator termination が必要だった | upstream fix が出て、pass/fail retry path 全体で capture-backed retry callback と clean local process exit が local で確認できたとき |
| retry flow で `stop_hook_active` が false のまま残ることがある | [Issue #20426](https://github.com/google-gemini/gemini-cli/issues/20426), [PR #20439](https://github.com/google-gemini/gemini-cli/pull/20439) | `stop_hook_active` best-effort と session metadata pending-retry check の二重 guard | stable release で reliable な `stop_hook_active` transition を local capture で確認できたときだけ metadata fallback を外す |
| hook schema / wiring の misconfiguration で enforcement が静かに無効になることがある | [Issue #13155](https://github.com/google-gemini/gemini-cli/issues/13155) | `cortex check` が `.gemini/settings.json`, `hooksConfig.enabled`, `hooks.AfterAgent` command wiring を検証する | これは local defense-in-depth なので upstream lifecycle と無関係に残す |

Operational review cadence:

1. Gemini CLI の minor release ごとに shared adapter validation lane を再実行し、結果に変化があれば `tests/fixtures/adapter_validation/gemini/` の live fixture / provenance を更新する
2. fallback guard を外すのは、upstream status と current live fixture evidence の両方が removal trigger を満たしたときだけ

## Bridge Overhead Expectations

- kernel dispatch は in-process なら millisecond scale
- end-to-end の Gemini hook latency は主に subprocess startup（`python -m cortex_ops_cli.gemini_hooks ...`）に支配される
- runtime latency regression check は `tests/test_runtime_latency_regression.py` で追跡している

## Stability Guidance

1. adapter の責務は narrow に保つ。event と payload normalization だけにする
2. policy decision は adapter ではなく kernel stop-path module に置く
3. provider の payload shape が変わったら adapter test も更新する
4. upstream runtime quirk はここに、リンクと observed impact つきで記録する
