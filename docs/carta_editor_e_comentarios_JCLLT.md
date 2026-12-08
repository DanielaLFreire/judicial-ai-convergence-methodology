# Carta de apresentação e Comments for the Editor · Artigo B · JCLLT (rascunho 04/12/2026)

Campos entre colchetes são seus. A carta vai ao editor, não aos revisores. Confirme na página de submissão onde cada texto deve ser colado.

---

## 1. Cover letter (anexar como arquivo ou colar no campo da carta)

Dear Professor Governatori and Editorial Board,

Please consider our manuscript, "A Data-to-AI Convergence Methodology for Auditing Judicial AI", for publication in the Journal of Computational Law and Legal Technology as an Original Research Article.

**What the paper does.** Brazil's National Council of Justice (CNJ) Resolution No. 615/2025 imposes binding duties on judicial AI (risk classification, impact assessment, registration, human supervision, adverse-event reporting), but no method turns them into controls, evidence and triggers that courts and oversight bodies can check. We propose a design-science artefact: twelve control elements in three layers with an eight-field audit microstructure, an Intelligibility Evidence Package, Refutation Logs as evidence of human oversight, and a set of twenty gates and triggers written as a status-ranked rule base. Every rule is labelled as binding, methodological or *de lege ferenda*, so that readers can see how much of the catalogue is law and how much is our proposal.

**Why it fits the journal.** The paper treats legal duties as checkable rules. It states the semantics of the rule base (undetermined and open states, exemptions that count only if filed and approved, a fixed order of precedence, deadlines evaluated against an explicit date), and it ships a reference implementation with automated tests. We are explicit about what the evaluator is not: it is not a defeasible-logic reasoner, it audits a snapshot of recorded evidence and not an execution trace, and it does not decide legal validity. We would welcome the Board's view on how the rule base could be mapped to LegalRuleML and defeasible deontic logic.

**Evaluation and its limits.** The evaluation uses a coverage matrix of the Resolution, a documentary application to the CNJ national mapping of 157 AI projects, five stress tests, an executable check of the rules, and a probe of public evidence on one court system, built only from public pages. All exercises were designed and run by the authors. The paper states that they show internal consistency and not external validity, and that validation in an operating court is future work.

**Related work and originality.** This manuscript has not been published and is not under consideration elsewhere. An earlier, broader manuscript by the same authors on the Brazilian judicial sector was previously submitted to another journal and is no longer under consideration there (it was rejected); the present paper is a separate, methodology-focused work with a different scope, and we are happy to provide the earlier version to the Editor. A companion manuscript on a judicial AI assessment framework (JAIAF) is under review at another venue; it is cited only as corroboration, anonymised for review, and no element of the methodology depends on it. [Confirm: the manuscripts share no text, tables or data, other than the methodological background that this paper builds on.]

**Length.** The manuscript is about 10,050 words including references, tables and figures (estimated from the compiled PDF, which also counts running headers), at the 10,000-word limit; the count may differ by method, and the declarations and the code statement may add a few words. We are grateful for the Editorial Office's note that the requirement may be relaxed if necessary, which the Office confirmed in correspondence.

**Supplementary material and code.** The supplementary file contains Template S0 (control cards for the remaining eleven elements and the secrecy access protocol) and templates S1 to S9. It is submitted with the manuscript through the system, as the Office advised. The rule base, verifier, 18 tests and four fictitious records are provided as an anonymised code archive uploaded with the submission under the MIT licence; a DOI-bearing repository can replace it at camera-ready.

**Use of AI tools.** The authors used an LLM-based assistant (Claude, Anthropic) for language editing, structural refinement, consistency checks across the manuscript, supplementary templates and code, and for reading public sources. The authors verified all sources, legal references, tables, rules and code, and take full responsibility for the content, accuracy and integrity of the work. The same statement appears in Section 3 of the manuscript. 

**Suggested reviewer (optional).** Nubia Regina Ventura, PhD and MSc in Civil Procedure (University of São Paulo), LLB (UNESP). Her work covers access to justice, repetitive litigation, artificial intelligence and legal systems; she is a member of the Law and Society Association, the Brazilian Network of Empirical Legal Studies (REED), the Legalgrounds Institute and the USP/CNPq research group on access to justice and repetitive litigation. [Authors: add current institution and e-mail; she has no collaboration, supervision or institutional tie with any author, to our knowledge.] [Optionally add one or two non-Brazilian reviewers in computational law or AI auditing.]

Thank you for your time and consideration.

Sincerely,
Daniela Lopes Freire (corresponding author), on behalf of Iryna Yevseyeva and Vítor Basto Fernandes
Postdoctoral Researcher, ICMC, University of São Paulo, Brazil | danielalfreire@icmc.usp.br | ORCID 0000-0002-5363-3608

---

## 2. Comments for the Editor (campo próprio da submissão)

**Conflicts of interest.** The authors declare no conflicts of interest with respect to this work. The first author is employed by a state court (TJSP) that is subject to CNJ Resolution 615/2025; no data, documents or systems of that court were used in this study. No financial or institutional relationship with CNJ, the Superior Court of Justice or the journal's editors.

**Prior and related submissions.** An earlier, broader manuscript by the same authors was previously submitted elsewhere and is no longer under consideration. A companion manuscript (JAIAF) is under review elsewhere and is cited in anonymised form. No other version of this manuscript has been submitted.

**Data and sources.** No datasets were generated. The figures analysed come from a public CNJ report. The public-evidence probe uses only public pages of the Superior Court of Justice and of the CNJ, read on 2 December 2026; the paper does not claim non-compliance by any court.

**Anonymisation.** Author names, affiliations, acknowledgement and contribution statements were removed from the manuscript and the supplementary file; the code is supplied as an archive without version-control history, and the PDFs carry empty author and title metadata. [Confirm once more before upload that the source archive carries no identifying information.]

**Source archive.** The manuscript is prepared in LaTeX with the journal class, and we submit the PDF and a single archive of the source files, as the guidelines allow.

---

## Verificações antes de enviar
1. Preencher nome, afiliação, e-mail, texto de uso de IA e, se quiser, revisores sugeridos.
2. Confirmar a frase sobre o JAIAF (nenhum texto, tabela ou dado compartilhado).
3. Conferir a contagem final de palavras depois de qualquer ajuste.
4. A carta diz que o suplementar vai junto; ele ainda precisa ser escrito.
5. Remover metadados dos PDFs e do arquivo-fonte (propriedades, comentários, histórico do repositório).
