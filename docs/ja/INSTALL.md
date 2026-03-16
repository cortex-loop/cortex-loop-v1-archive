# Install

英語の正本: [../INSTALL.md](../INSTALL.md)

この日本語版は、公開 install posture と live proof を日本語でたどるためのミラーです。差分が出た場合は英語版を正本とします。

## 現在の package availability

2026-03-16 時点で、`cortex-loop 0.1.0a2` は PyPI 上の final archival v1 release です。

現在の確認結果:

- `python3 -m pip index versions --pre cortex-loop` は `0.1.0a2` を返します
- `https://pypi.org/project/cortex-loop/0.1.0a2/` は live project page として解決します

`README.md` と `START_HERE.md` は、すでに public install path を案内しています。
この package version は enforcement-layer line の frozen v1 archive point であり、raw model に対する earned product-proof win を意味しません。

## 公開 install posture

基本経路:

```bash
pipx install cortex-loop
pipx upgrade cortex-loop
pipx uninstall cortex-loop
```

対応している上級者向け代替:

```bash
uv tool install cortex-loop
uv tool upgrade cortex-loop
uv tool uninstall cortex-loop
```

上級者向け・手動経路:

- raw `pip install`
- maintainer や local evaluation 向けの source checkout install

Docker を使わない trusted-host `cortex check` を promoted tool surface で走らせる場合:

- `pipx inject cortex-loop pytest`
- `uv tool install --with pytest cortex-loop`

`cortex check` の前に、使うリポジトリに合った baseline を選んでください。

- trusted local repo:
  - `cortex.toml` で `project.trust_profile = "trusted"` にする
  - `invariants.execution_mode = "host"` にする
- untrusted または container baseline:
  - デフォルトのまま使う
  - `docker` が `PATH` にあることを確認する

その後で:

```bash
cortex check
```

`cortex init` のあとに選べる runtime profile:

- `claude`: いちばん強い現行ランタイムで、標準の評価経路です
- `gemini`: shipped with watchlist です
- `openai`: experimental な native App Server surface です
- `openai-assisted`: experimental な bounded assisted OpenAI surface です。session-start context、短い kernel-owned completion preview、短い evidence-expectation line、1 回の kernel-derived corrective pass、そして current shared-harness pair を持ちますが、proof weight は supplemental-only のままです

現在の product-proof boundary:

- Cortex は truthful completion boundary に強いです。
- repo は raw model に対する net-positive product claim をまだ earned していません。

source checkout での maintainer path:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install . pytest
```

## PATH troubleshooting

- `pipx` で入れたのに shell から `cortex` が見つからない場合は `pipx ensurepath` を実行してください。
- `uv tool` で入れたのに shell から `cortex` が見つからない場合は `uv tool update-shell` を実行してください。
- shell が `pipx: command not found` と `uv: command not found` を返す場合は、どちらの tool surface もまだ入っていません。先に片方を入れてから上の install path に戻ってください。

## Proof status

- Local-artifact proof: 完了済み。[../../tests/test_install_surfaces.py](../../tests/test_install_surfaces.py) で local wheel を build し、isolated tool directories で `pipx` と `uv tool` を検証しています。`cortex --version`, `cortex-loop --version`, `cortex init`, `cortex runtime install --profile claude`, trusted-host `cortex check`, uninstall cleanup まで含みます。
- Live-index proof: `cortex-loop 0.1.0a2` に対して 2026-03-16 に完了済み。検証したコマンドは:
  - `pipx install cortex-loop`
  - `pipx inject cortex-loop pytest`
  - `cortex --version`
  - `cortex-loop --version`
  - `cortex init`
  - `cortex runtime install --profile claude`
  - trusted-host `cortex check`
  - `pipx upgrade cortex-loop`
  - `pipx uninstall cortex-loop`
  - `uv tool install cortex-loop`
  - `uv tool install --with pytest cortex-loop`
  - `uv tool upgrade cortex-loop`
  - `uv tool uninstall cortex-loop`

## Final V1 archive note

`cortex-loop 0.1.0a2` は final archival v1 enforcement-layer release です。
March 16 時点の repo truth はそのまま保存されます:

- Phase 8 は `blocked`
- Phase 9 は `landed`
- Phase 10 は `blocked`
- product claim は `withheld_not_yet_earned`

## 有効な release controls

現行 release surface は次のとおりです:

- GitHub repo home は `cortex-loop/cortex-loop`
- GitHub release controls は harden 済み
  - protected `main`
  - merge 前に CI 必須
  - linear history
  - merged branches の自動削除
  - secret scanning と push protection が有効
  - privileged maintainer には MFA 必須
- PyPI publish は `.github/workflows/publish.yml` から GitHub OIDC Trusted Publishing を使います。
- Tag publish 時には、対応する `CHANGELOG.md` の version section から GitHub Release も作成します。
- Workflow permissions は least-privilege に保っています:
  - CI/build jobs は read-only defaults
  - publish job だけ `id-token: write`
  - release-creation job だけ `contents: write`
- 長寿命の PyPI API token path は文書化も使用もしていません。
