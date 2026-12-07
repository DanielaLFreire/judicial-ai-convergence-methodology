# Executable prototype of the convergence-methodology rules (Article B)

Proof of concept that the gates and triggers of the methodology can be written as a **machine-checkable
status-ranked rule base** (deontic vocabulary, approved exemptions as the only form of defeat; not a full defeasible deontic logic) and applied to the artefacts the methodology already produces.

## Files
- `rules.yaml` : rules R1 ... R10 (R3b split into R3b-1 and R3b-2) with normative status [B]/[M]/[F], anchor, defeasibility, trigger, evidence
  fields and consequences (O obligation, F prohibition, S status declaration); parameters (illustrative thresholds).
- `verify.py` : verifier (safe AST evaluator, no `eval`). Python >= 3.9, PyYAML.
- `records/` : four fictitious records (Scenario A, compliant, defeater test, incomplete).
- `tests/test_rules.py` : 18 tests.

## Run
    python3 verify.py rules.yaml records/scenario_A.yaml --now 2026-11-27T12:00:00   # add --json for machine output
    python3 -I -m unittest discover -s tests -v

## Semantics (what the tests check)
1. A rule is `not_triggered`, `undetermined` (a trigger field is absent: **never a silent pass**), `defeated`, `ok`, `open` or `violation`.
2. Absent *completion* evidence (e.g. `fairness_review_done`) means "not done" (`open`); absent *trigger* evidence means "unknown".
3. A defeater counts only if filed on Sinapses **and** approved by the competent body, and **never** against a [B] rule.
4. [F] rules are advisory and neither control the response nor declare critical non-conformity.
5. Among live consequences the most restrictive action controls (severity table in `rules.yaml`); normative status ([B] over [M]) only breaks ties, and ties are reported together.
6. Deadlines: Art. 42 (72 h) and R7 (15 days) are evaluated against `--now`; the Art. 41 par. 4 deadline set by the CNIAJ overrides the 30-day default.

## Limits (state them in the paper)
- It checks **artefacts**, not legal validity of a judicial act. It does not interpret the Resolution; it encodes one reading of it.
- Thresholds (HOR 5 %/1 %, DIR 0.80, EOD 0.10, PSI 0.25) are **illustrative**, not calibrated or normative.
- Anchors were checked against the official PDF of Res. 615/2025 (27 Nov 2026). Res. 674/2026 amends only Art. 15 (Committee composition) and touches no rule. R7 has no anchor in the Resolution; the duty it serves rests on the CPC (Lei 13.105/2015, arts. 926-927 and 489 par. 1 VI, checked against the consolidated text), while the 15-day deadline and the suspension are methodological.
- Records are fictitious; no real court data were used. No claim of completeness or of external validation.
- The evaluator audits a snapshot of recorded evidence, not an execution trace, and evaluation is order-dependent when several fields are missing (reported gaps are a lower bound).
- A record without the adverse-event field is reported as an evidence gap for R8; the `compliant` record therefore states `adverse_event_identified_at: null` explicitly.
- Consolidation is a simple severity ordering, not a full defeasible-logic proof procedure (cf. Governatori-style or LegalRuleML encodings).
