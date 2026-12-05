# Data-to-AI Convergence Methodology for Auditing Judicial AI (CNJ Resolution 615/2025)

Working repository for **Article B** (methodological), prepared for the *Journal of Computational Law and Legal Technology* (JCLLT).
**Status: private, manuscript under preparation (target submission about 23 Dec 2026). Do not make public while the manuscript is in double-blind review.**

## Contents
| Path | What it is |
|---|---|
| `manuscript/` | LaTeX source in the JCLLT template (`main_B_JCLLT.tex`) and the two figures. The journal class `BVP_JCLLT.cls` is **not** included; download the template from the journal and place it in this folder. |
| `manuscript/figures/` | Script that generates Figure 2 (conceptual dashboard; values are illustrative). Figure 1 is provided only as a PDF. |
| `supplementary/` | Anonymised Supplementary Material (`supplementary_material_B_JCLLT.tex`): S0 control cards and secrecy access protocol, S1–S9 templates. |
| `prototype/` | Executable prototype of the status-ranked rule base R1–R10 (20 rules): rule base (`rules.yaml`), verifier (`verify.py`), four fictitious records and 18 tests. See `prototype/README.md`. |
| `docs/` | Change log of the review round and open items. |

## Build the manuscript
```
cd manuscript
pdflatex main_B_JCLLT.tex && pdflatex main_B_JCLLT.tex
```
Requires the journal class and the `soul`, `xurl`, `booktabs`, `array` packages.

## Run the prototype
```
cd prototype
pip install -r requirements.txt
python3 verify.py rules.yaml records/scenario_A.yaml --now 2026-11-27T12:00:00
python3 -I -m unittest discover -s tests -v
```

## Limits (read before citing)
- The prototype checks recorded artefacts, not the legal validity of a judicial act. Records are fictitious, thresholds illustrative.
- Legal anchors were checked against the official text of CNJ Resolution 615/2025 (27 Nov 2026). Resolution 674/2026 amends only Art. 15. Rule R7 has no anchor in the Resolution.
- No court data and no material from any specific court are included.

## Licence
Not yet defined. Choose a licence for code (for example MIT or Apache-2.0) and for text before the repository is opened.
