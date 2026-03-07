# Secure Defaults

英語の正本: [../SECURE_DEFAULTS.md](../SECURE_DEFAULTS.md)

この日本語版は、`TRUST_BOUNDARY.md` の companion として設定デフォルトを短く読むためのミラーです。差分が出た場合は英語版を正本とします。

## 推奨 baseline（trusted repo）

- `project.trust_profile = "trusted"`
- `invariants.execution_mode = "host"`
- `hooks.require_structured_stop_payload = true`
- `hooks.allow_message_stop_fallback = false`

## 推奨 baseline（untrusted repo）

- `project.trust_profile = "untrusted"`
- `invariants.execution_mode = "container"`
- `container_engine`, `container_image`, `container_workdir` を pin する
- structured stop payload requirement は有効のままにする

## 理由

- host-mode invariant は、任意の test code をそのまま手元のマシンで実行します。
- `trust_profile = "untrusted"` と host execution の組み合わせは policy で block されます。
- container mode は host mode より強いローカル boundary ですが、それでも configured container engine の上で、repository を container workdir に mount して動きます。
- structured stop payload は message parsing の曖昧さを減らします。
- message-trailer fallback は、一時的で明示的な場合にだけ使うべきです。
