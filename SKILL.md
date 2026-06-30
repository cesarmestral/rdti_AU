---
name: rd-tax-incentive-au
description: Produce or update an Australian R&D Tax Incentive (R&DTI) claim for a company, for one financial year, from the evidence already present in the current repository. Self-contained and project-agnostic (all guidance and government sources are bundled in the skill). Use when a user wants to prepare, refresh, or re-run an annual R&D tax claim; generate or cross-validate the two AusIndustry "Projects and activities" CSVs (core + supporting activities); write the Core/Supporting R&D activity summaries, project-level answers, or evidence register; or check the government guidance (ATO TA 2017/5, AusIndustry software sector guide) for updates. Triggers include "R&D tax incentive", "R&DTI", "AusIndustry claim", "R&D tax claim", "core/supporting R&D activities".
---

# Australian R&D Tax Incentive claim

Produce the documentation that lets a company self-assess and register its R&D activities for
one income year under **Division 355 ITAA 1997**, organised to mirror the AusIndustry
"Projects and activities" online form. Run **once per financial year**.

This skill guides the work; it does not replace a registered R&D tax adviser. The outputs are
internal supporting documentation, not tax advice. It is scoped to the **Australian** R&DTI;
for another jurisdiction the statute, administering body, form schema, deadlines and
eligibility tests must all be replaced (only the general workflow is portable).

## What is bundled in this skill (read-only, reusable)

```
<this-skill>/
├── SKILL.md
├── scripts/validate_forms.py
└── references/
    ├── eligibility-framework.md      (Division 355 s 355-25 / s 355-30 test)
    ├── csv-structure.md              (the AusIndustry form CSV schema)
    ├── evidence-gathering.md         (repo-agnostic evidence discovery + the Core/Supporting split)
    ├── style.md                      (hard rules: no em-dashes, 4000-char, terminology, honesty)
    ├── examples/                     (two official AusIndustry hypothetical case studies; the Far Side one has example form responses)
    └── guidance/
        ├── form-guidance.md              (Core-activity field-by-field guidance + draft-source map)
        ├── supporting-form-guidance.md   (Supporting-activity guidance + dominant-purpose test)
        ├── software-rd-guidance.md       (the software Core/Supporting split, per TA 2017/5 + sector guide)
        └── sources/                      (verbatim ATO TA 2017/5 + AusIndustry software sector guide, .md)
```

Everything the skill needs travels with it. Do **not** rely on any file outside this skill
folder except the target project's own repo (the evidence) and the per-project output folder
you create.

## Per-project outputs (you create these)

**Ask the user where outputs should go.** Suggest `docs/rd-tax-incentive/FY<years>/` (e.g.
`docs/rd-tax-incentive/FY2026-27/`) but use whatever location the project prefers. Each income
year gets its own `FY<years>/` folder containing: the two CSVs
(`core-activities-form.csv`, `supporting-activities-form.csv`), `project-form.md`, one
`core-activity-<n>-<slug>.md` per Core activity, `supporting-activities.md`, and
`evidence-register.md`. If the project already has a prior-year folder, read it as the
template; otherwise scaffold the file set using `references/csv-structure.md` as the schema.

## Before drafting: read these (all bundled)

`references/eligibility-framework.md`, `references/csv-structure.md`,
`references/evidence-gathering.md`, `references/style.md`,
`references/guidance/software-rd-guidance.md` (the load-bearing software split), and the two
official worked examples in `references/examples/` (model your summaries and CSV answers on
them; the Far Side example gives example responses for the form fields).

## Workflow

### 1. Scope the year and the activities
**Start from the user's brief.** The skill must be initialised with a prompt in which the user
states, at minimum: the **project name**, the **income year**, and the **Core and Supporting
activities** being claimed, with the **keywords/scope** for each. These are the company's own
self-assessment; do **not** infer them from the repo alone. If the user has not provided them,
ask for them in this shape before doing anything else.

Example kickoff prompt (illustrative only; replace with your project's real activities):

> We're submitting the Australian R&D Tax Incentive claim for the financial year
> 01/07/2025–30/06/2026 for the project "&lt;ProjectName&gt;". Document the eligible Core and
> Supporting R&D activities.
>
> Core activities we're claiming:
> 1. &lt;name&gt;: &lt;one-line scope and the keywords for the technical unknown it resolves&gt;.
> 2. &lt;name&gt;: &lt;…&gt;.
> 3. &lt;name&gt;: &lt;…&gt;.
>
> Supporting activities we're claiming:
> 1. Project Management.
> 2. Product Management: &lt;keywords, e.g. requirements research, competitive analysis, specs, user interviews&gt;.
> 3. Systems Architecture & Software Engineering: &lt;keywords: what is built so the Core experiments can be run&gt;.

Then confirm the income year (e.g. 1 July 2026 – 30 June 2027, label `FY2026-27`) and, for each
Core activity, the single technical unknown it resolves. Keep one technical unknown per Core
activity, and do not register a whole project or "the platform" as Core (a TA 2017/5 red flag).

### 2. Check the government guidance for updates
Fetch each source and compare against the bundled `references/guidance/sources/`:
- ATO Taxpayer Alert **TA 2017/5**: https://www.ato.gov.au/law/view/document?docid=TPA/TA20175/NAT/ATO/00001 (may block automated fetch; if so, ask the user to paste it).
- AusIndustry **Software development sector guide**: https://business.gov.au/grants-and-programs/research-and-development-tax-incentive/sector-guides-for-r-and-d-tax-incentive-applicants/software-development
- **AI-related activities and the R&DTI**: https://business.gov.au/grants-and-programs/research-and-development-tax-incentive/sector-guides-for-r-and-d-tax-incentive-applicants/artificial-intelligence (confirm the slug; business.gov.au reorganises sector-guide paths).
- **R&DTI overview & eligibility** (incl. the 10-month registration deadline): https://business.gov.au/grants-and-programs/research-and-development-tax-incentive
- **Guide to Interpretation** of s 355-25 / s 355-30: https://business.gov.au/grants-and-programs/research-and-development-tax-incentive/working-out-if-your-activities-are-eligible/guide-to-interpretation (confirm slug at fetch time).

If anything changed: update the bundled verbatim copies in `references/guidance/sources/`,
update the synthesis in `references/guidance/software-rd-guidance.md` and
`references/eligibility-framework.md`, and tell the user what changed and how it affects the
claim. If unchanged, note the date checked.

### 3. Create the year's output folder
In the per-project output location the user confirmed, create `FY<new>/`. If a prior-year
folder exists, copy it as the template; otherwise scaffold the file set (two CSVs,
`project-form.md`, one `core-activity-<n>-*.md` per Core activity, `supporting-activities.md`,
`evidence-register.md`) using `references/csv-structure.md`. Set the income-year headers and,
in the Core CSV, label the expenditure year columns for this year (prior-to-this-FY, this FY,
+1, +2, post +2).

### 4. Gather fresh evidence
Follow `references/evidence-gathering.md`: map the repo, then per activity locate the
experimental artifact (Core) and the source + tests (Supporting); scope to the income year
with `git log --since/--until`; **verify every cited path exists**. Keep the split: the Core
experiment is the measurement + modelling/simulation; software and its tests are Supporting.

### 5. Write the markdown summaries
For each Core activity write `core-activity-<n>-*.md` against the structure in
`references/eligibility-framework.md`: Description; Scope (Core vs Supporting); Hypothesis;
Technical unknowns; Established-science basis & prior-art; Systematic progression
(experiment → observation → evaluation → conclusion); New knowledge; Evidence register. Write
`supporting-activities.md` (each activity's description, dominant-purpose nexus, evidence;
keep any market-research dominant-purpose caveat) and `project-form.md` (objectives; documents
kept). Write `evidence-register.md`. Model the structure, tone and length on the official
worked examples in `references/examples/`. Apply `references/style.md` throughout (no
em-dashes; external-assessor terminology; honest status labels).

### 6. Generate the two CSVs
Draft each long-text answer cell from the matching markdown section (the draft-source map in
`references/guidance/form-guidance.md` / `supporting-form-guidance.md`); the Far Side example
responses in `references/examples/case-study-far-side-3d.md` are templates for these cells.
One activity column
per activity; placeholders = `n/a`; each cell ≤ 4000 chars; no em-dashes; leave structured
fields (Yes/No, dates, performer, expenditure) for the company with a suggested value in
Notes. **Build the CSV with Python's `csv` module (`QUOTE_MINIMAL` or `QUOTE_ALL`) so every
comma-bearing cell is correctly quoted**; never hand-assemble CSV lines, and re-validate after
any spreadsheet round-trip.

### 7. Cross-validate
Run the bundled validator against the output folder and fix until zero errors:
```
python3 <this-skill>/scripts/validate_forms.py <output-folder>/FY<new>
```
It checks: per-file column counts (7 metadata + one per activity, derived from each header),
≤4000-char cells, zero em-dashes (CSVs and markdown), `n/a` placeholders, presence of the
required questions, and warns on blank long-text answer cells.

### 8. Report open items
If the project keeps a cross-year index, add the new folder to it. Then tell the user the open
items that are not repo work (per `references/style.md`): **expenditure** figures and
apportionment; any **dominant-purpose** apportionment call on market-research-flavoured
supporting work; and the **governance** review (a suitably qualified company officer must
approve; segregate R&D expense). Note the registration deadline: within **10 months of
year-end**.

## Notes

- Editing the CSVs in Excel/Sheets can silently corrupt quoting and shift cells across
  columns; always re-run the validator after any external edit, and repair by re-writing the
  affected rows with the `csv` module rather than by hand.
- Do not invent Yes/No, dates, or dollar figures; suggest in Notes and let the company confirm.
- The bundled `references/` are reusable and read-only; only the per-project `FY<years>/`
  outputs change each year. If the AusIndustry form wording changes, update
  `references/csv-structure.md` and the field-substring lists in `scripts/validate_forms.py`.
