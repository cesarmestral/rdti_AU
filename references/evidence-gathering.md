# Gathering evidence from the project repository

Each year, gather evidence from the repository so the summaries and the evidence register
reflect that income year's work. The claim is only defensible if every cited artifact
actually exists and supports the stated experiment.

## What is the experiment vs what is supporting (critical)

Per ATO TA 2017/5 and the AusIndustry software sector guide (`guidance/software-rd-guidance.md`,
bundled), the **Core experiment** is the **measurement and the mathematical
modelling/simulation** that resolves the technical unknown; it is **not** the software or its
test suites. Use this split to decide what to collect:

| For each Core activity, collect | For Supporting, collect |
|---|---|
| the design spec(s); the **experimental artifact** (a measurement/benchmark dataset, a simulation or model and its outputs, a formal-analysis or prior-art study) that tests the hypothesis | the implementation source code, and the unit/integration/system/acceptance **test suites** that verify it |
| the dated **result** (snapshot date + numbers) | the project- and product-management records |

Never present a unit/integration/system/acceptance/requirements test as the Core experiment;
cite it only as supporting verification, explicitly labelled. If a claimed Core activity has
**no genuine experimental artifact** (only software and tests), it is probably not a core R&D
activity (a TA 2017/5 red flag); do not manufacture one.

## How to discover evidence in any repository

1. **Map the repo.** Read the top-level `README`, any `docs/` index, and architecture/spec
   documents to learn where specifications, research, models/simulations, datasets/benchmarks,
   and tests live.
2. **Per claimed activity, locate the artifacts** above (experiment for Core; source + tests
   for Supporting). Spawn parallel exploration agents (one per activity) to search by
   filename, content, and convention; each returns candidate paths + a 1-3 sentence note on
   what unknown/hypothesis it addresses and the method.
3. **Scope to the income year.** Use `git log --since=<FY-start> --until=<FY-end>` (and
   `--name-only`) to find artifacts created or changed during the claim year, and to evidence
   the systematic progression over time.
4. **Verify every path** with `test -e` before citing it; prefer exact paths over globs.
5. **Capture dated results** (the snapshot date and the numbers), never moving/live figures.
6. **Record the split** in the evidence register: which artifacts are the Core experiment vs
   Supporting verification, per activity.

## Implementation-status framing

If the project's first release is a prototype/pilot that is itself a live experiment for the
eventual product (e.g. an early or centralized implementation that is being field-tested and
tuned before a later, harder build), document that status: it can be directly part of the R&D,
and the later build may remain genuine R&D. Update the status each year.

---

## Worked example (illustrative, generic)

For authoritative, end-to-end worked examples (including example registration responses), read
the two official AusIndustry case studies bundled in `../examples/`
(`case-study-machine-learning.md`, `case-study-far-side-3d.md`). The shapes below are a quick
generic summary of the artifact *shapes* to look for (not paths to copy): a software/AI company
claiming Core experimental activities plus Supporting engineering and management:

- *Core experiment evidence.* A dated benchmark/measurement result (the system's score vs an
  established baseline) plus its evaluation methodology; a quantitative model or simulation
  and its parameter-sweep / sensitivity outputs; a design specification plus a formal-analysis
  or prior-art study that establishes the technical unknown.
- *Supporting evidence.* The implementation source code and its unit/integration/system test
  suites; project-management records (plans, traceability, a feature/issue register);
  product-management records (requirements, competitive analysis, user/customer research);
  architecture documentation.
- *Founding basis.* A research paper or technical write-up establishing the conjecture and
  citing the established-science basis.
