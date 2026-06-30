# AusIndustry form CSV structure

The two CSVs mirror the AusIndustry "Projects and activities" online form so each cell can
be pasted into the matching field. **The prior financial year's CSV is the working
template** (copy and adapt). This file is the canonical schema if regenerating from scratch.

## Columns (7 metadata + one per activity)

`Section, Field / question, Input type, Required, Limit / format, Options (where applicable),
Notes & suggested source,` then **one column per activity** (so the column count is
`7 + number of activities`; with 3 activities it is 10):

- Core CSV: one column per Core activity (e.g. `Core Activity 1: …`, `Core Activity 2: …`).
- Supporting CSV: one column per Supporting activity (e.g. `Supporting Activity S1: …`).

Any number of activities works: `validate_forms.py` derives the expected width from each
file's own header row and checks every data row against it.

## Conventions

- Write with `csv.QUOTE_MINIMAL` or `QUOTE_ALL`; every long answer contains commas, so it
  **must** be a properly quoted field. (Editing in Excel/Sheets can silently break quoting;
  always re-run `validate_forms.py` after any spreadsheet round-trip.)
- "Not applicable" metadata cells (Limit, Options) = `n/a` (never blank, never a dash).
- The `Required` column takes `Yes`, `No`, or `Conditional` (Conditional is the
  "Company(ies) performing the activities" row, required only when "Who performed?" is not
  solely the R&D company).
- Long-text answer cells: **≤ 4000 characters** each (the AusIndustry limit).
- **No em-dashes** anywhere (project style). Use `()`, `;`, `:`, or `,`.
- Each long-text answer is drafted from the matching section of that activity's markdown
  summary (see the draft-source map in `guidance/form-guidance.md`
  and `guidance/supporting-form-guidance.md`).
- Structured fields (Yes/No, dates, performer, expenditure) are left for the company to
  confirm; put a suggested value in the Notes column, not an invented answer.

## Core CSV field rows (in order)

Identification: previously-registered? · Name · **Describe** (long) · Project.
Eligibility checks: excluded category? (s 355-25(2)) · Who performed? · Company(ies) ·
Commences after income period? · Start/end dates · IR&D Determination?
Outcome could not be known: How determined? (multi-select) · **Sources investigated**
(long, required) · **Why a competent professional couldn't know** (long).
Hypothesis/experiment/evaluation/conclusions: **Hypothesis** · **Experiment** ·
**Evaluation** · **Conclusions** (all long).
Evidence: evidence kept? (multi-select).
New knowledge: purpose to generate new knowledge? (Yes/No) · **What new knowledge intended
to produce** (long, **required** by the current AusIndustry form).
Expenditure (per income year): estimated (income period) · prior to `<FY>` · anticipated
`<FY>` · `<FY+1>` · `<FY+2>` · post `<FY+2>` · total. **Re-label the year columns each year.**

## Supporting CSV field rows (in order)

Identification: previously-registered? · Name · **Describe** (long).
Relationship to core: **Which core activities supported** (multi-select, required) · **How
it directly supported the core activities** (long).
Who/when/expenditure: Who performed? · Company(ies) · When conducted? · Estimated
expenditure (single income-year field, unlike Core's multi-year breakdown).
Eligibility / dominant purpose: excluded category? · produces/relates to a good or service?
· **dominant purpose of supporting core R&D?** (the three triggers for the dominant-purpose
test).
Evidence: **evidence kept** (long).

## Markdown summaries in the FY folder

- `core-activity-N-*.md`; one per Core activity, structured: Description · Scope (Core vs
  Supporting) · Hypothesis · Technical unknowns · Established-science basis & prior-art ·
  Systematic progression (experiment/observation/evaluation/conclusion) · New knowledge ·
  Evidence register.
- `supporting-activities.md`; S1/S2/S3, each: Description · Direct-relationship /
  dominant-purpose nexus · Evidence.
- `project-form.md`; project-level long answers (objectives; documents kept).
- `evidence-register.md`; claim → repo-artifact map.
