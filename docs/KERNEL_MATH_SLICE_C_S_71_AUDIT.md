# C-S-71 Audit — Bounded OpenAI Assisted Adapter Preservation

## Repo / workflow state

- branch: `codex/kernel-math-method-hardening`
- start `HEAD`: `8da11502a83455338edfd6422a02202ef5830eb1`
- tree at session start: clean
- workflow mode: explicit non-session manual branch; no publish, no reconcile

## Authority surfaces used

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_MASTER_PLAN.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/ADAPTERS.md`
- `docs/ADAPTER_VALIDATION.md`
- `docs/CORTEX_REALIZATION_MODEL.md`

## First-principles framing

- Gap 4 remained active from the true post-`C-S-70` boundary.
- The strongest honest next move was not another Gemini seam, not OpenAI
  native post-hoc forwarding, and not a cross-adapter quotient that still
  needs a stronger shared claim-bearing subset definition.
- OpenAI assisted already embodies one bounded correction law and one bounded
  terminal-state law. The missing progress was proof that witness-only bridge
  detail does not rewrite that assisted control meaning.

## Winner selection

- Winner: OpenAI assisted control-state preservation.
- Why it beat the other candidates:
  - it is the strongest live adapter seam for the ideal-kernel question of
    whether a humane runtime still behaves as projection from kernel-owned stop
    meaning rather than as a second planner;
  - native OpenAI is closer to forwarding and therefore less strategically
    informative about bridge-authored meaning;
  - a cross-adapter common quotient remains too representation-hungry to beat
    one direct single-adapter theorem from this boundary;
  - no blocker was needed because the assisted control subset is already
    explicit in live code.

## Exact theorem surface

The bounded theorem tightened here is:

- if the assisted first-stop correction subset is fixed
- and the final assisted terminal subset is fixed
- and only witness-bearing warnings, repair targets, objective-gap prose,
  diagnostic detail, or stuck narrative detail are changed
- then the OpenAI assisted bridge keeps the same control-state output:
  - whether `correction_triggered` is `true` or `false`
  - whether `turn_attempt_count` is `1` or `2`
  - which `assisted_terminal_state` is emitted:
    - `completed`
    - `stuck`
    - `bounded_halt`
    - `bounded_incomplete`

This theorem does not freeze prompt phrasing, warning text, repair-target
wording, or explanatory details.

## Files changed

- `tests/test_openai_app_server_bridge.py`
- `docs/KERNEL_MATH_MASTER_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_SLICE_C_S_71_AUDIT.md`

## Strongest proof added

- `_should_attempt_assisted_correction(...)` already fixes correction-trigger
  behavior from a small stop subset in
  `cortex_ops_cli/openai_app_server_bridge.py:567-575`.
- `_assisted_terminal_state(...)` already fixes final assisted terminal class
  from a small stop subset in
  `cortex_ops_cli/openai_app_server_bridge.py:577-591`.
- `_run_assisted_mode(...)` turns those helper outputs into the emitted bridge
  quotient in `cortex_ops_cli/openai_app_server_bridge.py:694-768`.
- focused theorem tests now prove that witness-only variation does not change
  that quotient across four live families:
  - completed after one bounded correction pass
  - bounded halt without a correction pass
  - bounded incomplete after one bounded correction pass
  - truthful stuck without a correction pass

## Commands / verification

- `python3 -m pytest -q tests/test_openai_app_server_bridge.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

## Residual defect after landing

- This is still only one bounded OpenAI assisted theorem seam.
- It does not yet prove native OpenAI preservation.
- It does not yet prove a shared cross-adapter control quotient.
- It does not yet prove full adapter preservation.

## Final verdict

- `C-S-71` lands one real bounded Gap-4 theorem slice.
- The assisted bridge now has direct proof that witness-only bridge detail does
  not rewrite its bounded correction/terminal control state.
