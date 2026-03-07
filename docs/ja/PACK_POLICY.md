# Pack Policy (`0.1`)

英語の正本: [../PACK_POLICY.md](../PACK_POLICY.md)

この日本語版は、pack trust posture と pack-author workflow のミラーです。差分が出た場合は英語版を正本とします。

[../../packs/README.md](../../packs/README.md) は manifest format と loader mechanics の説明です。この文書は `0.1` に限った次の問いに答えます。

- pack は何として許されるのか
- official review とは何を意味するのか
- local/private pack ではどの risk が user 側へ移るのか
- Cortex を plugin platform に変えずに pack を author するにはどうするのか

## `0.1` の posture

Pack は manifest-first な stop-path extension です。plugin ではありません。

`0.1` では、pack surface を意図的に小さく保ちます。

- official pack は curated で、manual review され、数も少ない
- local/private pack は power user 向けにサポートする
- public registry や marketplace の story は持たない
- 任意の lifecycle code や plugin hook の story も持たない

現時点でこの repo にある shipped pack surface も、意図的に小さいままです。

- `packs/python_service.toml`
  - validation 用の reference fixture
- `packs/python_library.toml`
  - 実在する domain pack の example

もし pack の story に new engine、dynamic hook、open-ended な extension power が必要なら、それは `0.1` の範囲外です。

## Official review の意味

official pack とは、この repo で保守され、通常の release process で ship される pack のことです。

official review とは、maintainer が次を 1 回の通し読みで確認したという意味です。

- manifest shape と path
- 参照している invariant file
- 必要なら temporal protocol example
- validation coverage
- security checklist compliance

`0.1` の official pack は、次の review constraint を満たすべきです。

- invariant code に network access がない
- secret scraping や credential harvesting をしない
- `cortex.store` のような kernel internal を import しない
- hidden な subprocess behavior を持たない。必要なら narrow で justified で source 上 obvious であること
- validation 対象 repository の外で side effect の重い invariant を走らせない
- environment-dependent な magic より deterministic な check を優先する

official review だからといって、どの repository でも安全に動くという意味ではありません。host と container の trust judgment は、repository と invariant execution mode に依存します。

## Local / private の意味

local/private pack は、kernel を変えずに domain judgment を入れたい team や power user のためのものです。

Cortex は、あなた自身が review しない限り、それを reviewed 扱いしません。

local/private pack を load するなら、次を trust することになります。

- manifest が指している path
- その path が実行する invariant code
- その test が依存する temporal protocol logic

local/private pack が向いているのは:

- internal team convention
- domain-specific invariant suite
- public release surface に載せたくない private stop-path extension

逆に、任意の plugin behavior を裏口から入れるためのものではありません。Cortex が読むのは、kernel が理解する manifest field だけです。

## Pack author path

### 1. reference manifest から始める

出発点は次です。

- `../../packs/python_service.toml`
- `../../packs/python_library.toml`

Schema は引き続き:

```toml
schema = "cortex_pack_v1"
```

サポートしている declaration type は [../../packs/README.md](../../packs/README.md) にあります。

### 2. reference invariant example から始める

style baseline として次を使ってください。

- `../../tests/packs/python_service/test_python_service_pack_invariants.py`
- `../../examples/packs/python_library/test_python_library_pack_invariants.py`

### 3. reference temporal protocol example から始める

session-order enforcement が必要なら、次を使います。

- `../../examples/packs/python_library/test_temporal_protocol.py`

この example は private store internal ではなく public な `cortex session-events` surface を使います。

### 4. pack を end-to-end で検証する

最低限の validation checklist:

1. `cortex.toml` の `[packs].paths` に manifest を追加する
2. `cortex check` を走らせる
3. 省いた extra challenge category が missing として出ることを確認する
4. invariant result に、その pack test path が出ることを確認する
5. blocklist change を使うなら pre-tool gate に反映されることを確認する
6. この repo 内で author するなら、関連 test も走らせる

```bash
python3 -m pytest -q tests/test_packs.py
```

### 5. security checklist を通す

ready と見なす前に、次を確認してください。

- invariant file が network call をしない
- invariant file が secret や home-directory credential を読まない
- invariant file が kernel internal を import しない
- subprocess usage は narrow で obvious か、まったくない
- check は validation 対象 repository の範囲にとどまる
- trusted repository にだけ host execution を使う
- untrusted repository では container execution を使う

## Pack がやらないこと

Pack は次のものではありません。

- plugin API
- generic automation framework
- marketplace ecosystem
- kernel stop path を迂回するための手段

Pack story が魅力を保てるのは、境界を保つからです。manifest を置き、domain invariant を指し、`cortex check` を走らせ、既存の stop path を通してその domain expectation を enforcement する。それ以上には広げません。
