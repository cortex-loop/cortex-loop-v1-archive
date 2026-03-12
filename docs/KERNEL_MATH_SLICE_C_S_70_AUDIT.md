# C-S-70 Audit — Bounded Gemini Adapter Preservation

## Repo / workflow state

- branch: `codex/kernel-math-method-hardening`
- start `HEAD`: `ba72c9b1d8957b34bf8871d3c276cec5df3dff8f`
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

## First-principles framing

- Gap 4 was active from the true post-`C-S-69` boundary.
- The strongest honest bounded seam was the shipped Gemini `AfterAgent` bridge,
  not a broader adapter family or output-boundary rewrite.
- The live Gemini bridge already embodied the target control-class behavior in
  `cortex_ops_cli/gemini_hooks.py`; the missing progress was proof that
  witness-only detail could not rewrite that control class when the
  bridge-relevant stop/control surface stayed fixed.

## Winner selection

- Winner: bounded Gemini `AfterAgent` adapter preservation.
- Why it beat the other candidates:
  - the user-specified Gemini seam was already live and did not require jumping
    to OpenAI or a cross-adapter abstraction;
  - no runtime contradiction forced a bridge redesign;
  - a focused proof slice here gave a more credible Gap-4 gain than prose-only
    commentary about broader adapter preservation.

## Exact theorem surface

The bounded theorem tightened here is:

- if the Gemini `AfterAgent` bridge-local retry context is fixed
- and the Gemini-relevant stop/control surface is fixed
- and only witness-bearing warnings, repair targets, requirement/truth report
  detail, or stuck narrative detail are changed
- then Gemini keeps the same control-class output:
  - clean pass -> no deny/stop payload beyond non-blocking warning behavior
  - repair/reorient -> `decision = "deny"`
  - terminal halt / stuck -> `continue = false`

This theorem does not freeze `reason`, `stopReason`, or `systemMessage`
phrasing, and it does not yet prove every Gemini path or every shipped
adapter.

## Files changed

- `tests/test_gemini_hooks_bridge.py`
- `docs/KERNEL_MATH_MASTER_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_SLICE_C_S_70_AUDIT.md`

## Strongest proof added

- helper functions in `tests/test_gemini_hooks_bridge.py:36-55` project the
  bounded Gemini control classes directly from `_to_gemini_output(...)`;
- focused theorem tests in `tests/test_gemini_hooks_bridge.py:591-793` hold
  fixed the bridge-relevant stop/control surface while varying only witness
  detail across five live families:
  - clean pass with warning variation
  - reorient deny with reason/repair variation
  - gate-driven deny with requirement/truth report variation
  - halt stop with objective-gap narrative variation
  - stuck stop with stuck-declaration narrative variation
- those tests prove control-class invariance while allowing `reason`,
  `stopReason`, and `systemMessage` detail to move.

## Commands / verification

- `python3 -m pytest -q tests/test_gemini_hooks_bridge.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

## Residual defect after landing

- This is still only one bounded Gemini `AfterAgent` theorem seam.
- It does not yet prove the same preservation result for every Gemini output
  path.
- It does not yet prove broader shipped-adapter preservation.

## Final verdict

- `C-S-70` lands one real bounded Gap-4 theorem slice.
- The Gemini `AfterAgent` bridge now has direct proof that witness-only
  variation does not rewrite its control-class output when the underlying
  stop/control surface is already fixed.
