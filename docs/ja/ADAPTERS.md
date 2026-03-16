# Adapter Reference

英語の正本: [../ADAPTERS.md](../ADAPTERS.md)

この日本語版は、runtime adapter boundary と shipped profile の現状を日本語で読むためのミラーです。差分が出た場合は英語版を正本とします。

`0.1` adapter claim の release contract と readiness evidence は [../ADAPTER_VALIDATION.md](../ADAPTER_VALIDATION.md) にあります。この文書は、ユーザー向けの runtime status と caveat reference を担当します。実装マップの詳細は [../dossiers/ADAPTER_IMPLEMENTATION_DOSSIER.md](../dossiers/ADAPTER_IMPLEMENTATION_DOSSIER.md)、dated な cross-runtime critique-support packet は [../MODEL_KERNEL_ADAPTER_AUDIT.md](../MODEL_KERNEL_ADAPTER_AUDIT.md) にあります。現在の状態主張の committed provenance は [../../tests/fixtures/adapter_validation/claude/PROVENANCE.json](../../tests/fixtures/adapter_validation/claude/PROVENANCE.json)、[../../tests/fixtures/adapter_validation/gemini/PROVENANCE.json](../../tests/fixtures/adapter_validation/gemini/PROVENANCE.json)、[../../tests/fixtures/adapter_validation/openai/PROVENANCE.json](../../tests/fixtures/adapter_validation/openai/PROVENANCE.json) にあります。

Kernel rule:

- `cortex/` の enforcement module は runtime-agnostic です
- runtime-specific な event / payload translation は `cortex/adapters.py` に属します
- runtime-specific な native rendering は provider ごとの hook / bridge layer に属します
- kernel の `stop_stage` と completion meaning が本体で、bridge はそれを host-native に表現するだけで別の strategy policy を発明しません

## Runtime Summary

| Runtime | Adapter | Install profile | Status | Profile doc |
| --- | --- | --- | --- | --- |
| Generic | `cortex.adapters:GenericAdapter` | n/a | Stable | n/a |
| Claude Code | `cortex.adapters.claude:ClaudeAdapter` | `claude` | Shipped | [../../claude/CLAUDE.md](../../claude/CLAUDE.md) |
| Gemini CLI | `cortex.adapters.gemini:GeminiAdapter` | `gemini` | Shipped with watchlist | [../../gemini/GEMINI.md](../../gemini/GEMINI.md) |
| OpenAI Codex App Server (native) | `cortex.adapters.openai:OpenAIAdapter` | `openai` | Experimental | [../../openai/OPENAI.md](../../openai/OPENAI.md) |
| OpenAI Codex App Server (assisted) | `cortex.adapters.openai:OpenAIAdapter` | `openai-assisted` | Experimental | [../../openai/OPENAI.md](../../openai/OPENAI.md) |

`cortex runtime install` が書き込むのは、上記の provider-specific adapter path です。provider submodule なしの互換 alias (`cortex.adapters:ClaudeAdapter`, `cortex.adapters:GeminiAdapter`, `cortex.adapters:OpenAIAdapter`) も読めますが、shipped profile doc は実際に `cortex runtime install` が書く path を説明します。

現在の product-proof truth:

- Cortex は truthful completion boundary に強いです。
- ただし repo はまだ raw model に対する net-positive product claim を earned していません。
- Phase 9 は 2026-03-16 の truthful-withheld endpoint で `landed` しました。
- この checked-out status surface は final archival v1 runtime reference point です。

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
- Claude `SessionStart` に native runtime defaults を seed し、startup completion preview が installed hook surface に流れるようにする
- Claude の file-path tool payload を canonical `target_files` / `planned_files` に正規化する
- `PostToolUseFailure` を canonical post-tool failure path に渡し、retry / stop の意味は kernel に残す
- 正規化後の canonical stop-path input を保つ
- runtime hook bridge schema は versioned（`claude_native_v1`, rollback `legacy_json_v0`）で、`.claude/settings.json` に pin される
- native `Stop` hook output は kernel `stop_stage` をそのまま表現し、truthful `stuck` では `continue=false` と `stopReason` を使って clean exit させる

Use when:

- `cortex runtime install --profile claude` で入れた Claude profile wiring を使うとき

Current live status:

- Claude は現時点でいちばん強いランタイムです。実際の Claude Code run で、truthful pass と truthful failure が shared harness 上で確認できています。
- `Shipped` としているのは、残る caveat が version-sensitivity と proof-pressure 下の boundedness であって、adapter 自体の boundary-critical gap ではないからです。
- current local `claude-code 2.1.76` では `SessionStart` が startup の pass / negative lane で観測され、`adapter_caveat` lane では `resume` と `PostToolUseFailure` も live に観測されています。

## GeminiAdapter

Purpose:

- Gemini CLI hook payload（`SessionStart`, `BeforeTool`, `AfterTool`, `AfterAgent`）を canonical kernel input に変換する

Behavior:

- Gemini hook event name を kernel event に map する
- native `SessionStart` では、先頭に短い kernel-owned completion preview を出す
- non-low-friction native session では、その preview に evidence-validity reminder が 1 行入る
- `localized_edit/standard` と `localized_edit/strict` では、さらに `Do not broaden scope beyond declared task targets.` という boundedness reminder が 1 行入る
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
- fresh current evidence では、2026-03-15 の critique audit が mixed `0.33.1` spotcheck を保存しており、2026-03-16 の current Phase 9 packet は route-valid な shared-harness native row を 1 本追加しました。その row は `localized_edit/strict` まで到達しましたが、still `failed_invariants` でした。したがって Gemini の latest-local status は cleanly revalidated ではなく mixed のままです。

## OpenAIAdapter

Purpose:

- OpenAI / Codex App Server event を canonical kernel event に正規化する

Behavior:

- approval request を `pre_tool_use`、command completion を `post_tool_use`、`turn/completed` を `stop` に map する
- `final_text` があれば canonical `last_assistant_message` に写す
- adapter の責務は payload normalization までに留め、enforcement decision は kernel hook 側に残す
- `.codex/cortex_openai_bridge.json` を使う `openai` / `openai-assisted` 両 profile と組み合わせて動く
- bridge run output には `enforcement_pass` と並んで、kernel stop verdict summary field（`feedback_mode`, `recommend_revert`, `stop_stage`, stuck metadata）が残る

Mode split:

- native mode (`openai`) は honest experimental baseline です。1 turn のあと post-hoc stop audit を行います。
- assisted mode (`openai-assisted`) は explicit and bounded です。session-start context、短い kernel-owned completion preview、短い evidence expectation、そして必要なら 1 回の bounded corrective turn を持ちます。
- assisted mode は kernel-owned stop output から corrective brief を作りますが、planner doctrine や repeated automated retry は追加しません。

Current experimental status:

- latest-stable local `codex-cli 0.111.0` で、clean install、runtime check、truthful malformed-stop rejection、truthful `truth_gap` failure、approval-blocking caveat lane など複数の重要経路が確認できています。
- `probe-model` と `probe-approval-blocking` はともに live-proven です。mutating-workspace probe では blocked decline が観測されましたが、network-sensitive probe と destructive-git probe は hard failure ではなく `pre_tool_use_approval_not_observed` limitation gap を返しました。
- それでも `Experimental` のままなのは、latest stable surface で boundary-critical な部分が 1 つまだ不安定だからです。それが positive strict close です。
- native OpenAI は current product-proof weight では blocked / non-row-capturable のままです。fresh native rerun では bug fix と target-test pass があっても terminal `Stop` を clean に row-capture できないケースが残ります。
- fresh current OpenAI truth は、dated support evidence と current Phase 9 packet に明示的に split されています。2026-03-15 critique audit は mixed native / assisted spotcheck を保存し、2026-03-16 current packet は row-capturable な assisted shared-harness pair を 1 本追加しました。startup preview と evidence expectation は present で、1 回の bounded corrective pass も起きましたが、assisted Cortex row は still `failed_challenges` / `bounded_incomplete` で 1 つ repair target が残りました。
- Assisted mode は、この弱い native surface 上で product をより現実にする explicit path ですが、current pair があっても proof weight は supplemental-only のままで、native OpenAI truth の代替にはなりません。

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
