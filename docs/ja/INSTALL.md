# Install

英語の正本: [../INSTALL.md](../INSTALL.md)

この日本語版は、公開 install posture と live proof を日本語でたどるためのミラーです。差分が出た場合は英語版を正本とします。

## 現在の package availability

2026-03-07 時点で、`cortex-loop 0.1.0a1` は PyPI に公開されています。

現在の確認結果:

- `python3 -m pip index versions --pre cortex-loop` は `0.1.0a1` を返します
- `https://pypi.org/project/cortex-loop/0.1.0a1/` は live project page として解決します

`README.md` と `START_HERE.md` は、すでに public install path を案内しています。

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

`pipx install cortex-loop` や `uv tool install cortex-loop` は、Cortex CLI を
ユーザー環境に 1 回インストールするだけで、まだ今のプロジェクトには何も
書き込みません。

このマシンで trusted な project に対して最初の check を行う基本経路:

```bash
cd my-project
cortex init --profile claude
cortex check
```

`cortex init --profile claude` は、その project root の中にだけファイルを書き込み、
`trusted-local` baseline を選び、Claude wiring までを 1 コマンドで行います。

より厳しい local container path が必要なら:

```bash
cortex init --baseline untrusted-container --profile claude
```

その場合は `docker` が `PATH` にあることを確認してください。

runtime 側の前提も残ります:

- Claude Code: `claude` または `claude-code` がインストールされ、利用可能であること
- Gemini CLI: `gemini` がインストールされ、利用可能であること
- OpenAI Codex App Server: bridge / runtime surface がインストールされ、到達可能であること

Python project で `cortex check` が Cortex 側の fallback test runner を使っていると警告した場合は、project の実際の environment を activate するか、`[invariants].pytest_bin` を設定してください。

source checkout での maintainer path:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install . pytest
```

## PATH troubleshooting

- shell が `pipx: command not found` と `uv: command not found` を返す場合は、まだどちらの tool surface も入っていません。先にどちらかをインストールしてから戻ってください。
- `pipx` で入れたのに shell から `cortex` が見つからない場合は `pipx ensurepath` を実行してください。
- `uv tool` で入れたのに shell から `cortex` が見つからない場合は `uv tool update-shell` を実行してください。

## Proof status

- Local-artifact proof: 完了済み。[../../tests/test_install_surfaces.py](../../tests/test_install_surfaces.py) で local wheel を build し、isolated tool directories で `pipx` と `uv tool` を検証しています。`cortex --version`, `cortex-loop --version`, `cortex init --profile claude`, `cortex check`, uninstall cleanup まで含みます。
- Live-index proof: `cortex-loop 0.1.0a1` に対して 2026-03-07 に完了済みです。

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
