# Writing style & conventions

The pack is a technical/financial record that must read as human-written and survive ATO /
AusIndustry review. Apply these throughout the markdown summaries and the CSV cells.

## Hard rules

- **No em-dashes (`—`).** Use `()`, `;`, `:`, or `,` per context. `validate_forms.py` fails
  the build if any em-dash appears. (En-dashes in ranges/dates like `1 July 2025 – 30 June
  2026`, arrows `→`, and the minus sign `−` in formulas are fine.)
- **Every CSV cell ≤ 4000 characters** (the AusIndustry long-text limit; `validate_forms.py`
  enforces it on all cells). Trim, don't overflow.
- **Company voice:** "The company…", "We…". Plain, specific, no marketing language.
- **One technical unknown per Core activity.** Do not bundle; do not describe "the platform"
  or a whole project as the R&D (a TA 2017/5 red flag).

## Terminology

The report is read by an **external technical assessor** (a scientist or engineer reviewing
the claim for AusIndustry/ATO) who does not know the company's internal vocabulary. Use
**standard technical and scientific terminology** that any competent professional in the
field can follow.

- **Do not use company-internal acronyms, codenames or product jargon** (internal codenames,
  token tickers, product-specific abbreviations). They are meaningless to an external
  reviewer.
- Where an internal concept must be named, introduce it with a **plain technical description
  on first use** and use the descriptive term thereafter (describe what the thing *is* in
  field-standard language, not by an internal label).
- Keep mathematical, scientific and engineering terminology precise and standard; those ARE
  understandable to the assessor. It is only the *company-internal* labels to avoid.
- If the project has a glossary, use it to *translate away from* internal terms, not to
  import them into the report.

## Honesty (defensibility)

- Label the **status** of each experiment accurately: implemented-and-measured vs
  modelling-in-progress vs prior-art/design stage. Do not present in-progress work as
  finished.
- Cite **dated** results (the measurement/snapshot date), not moving or live numbers.
- Only cite artifacts that **exist**; verify every path.
- Keep the **software Core/Supporting split** explicit (testing is a Supporting activity, not
  a Core experiment), and keep any **dominant-purpose caveat** on Supporting activities that
  could be characterised as market research (e.g. competitive analysis and user interviews
  are claimable only for the dominant purpose of supporting core R&D; apportion the rest).

## Structured fields and expenditure

- Leave Yes/No, performer, dates and expenditure for the company to confirm; put a
  **suggested** value in the Notes column, not an invented answer.
- Expenditure figures are typically **not in the repo**; flag that they must be compiled
  separately (payroll, contractors, cloud/compute and other R&D inputs), apportioned per
  activity, mindful of the TA 2017/5 expenditure cautions (no acquiring-tech costs;
  reasonable apportionment; at-risk/"conducted for" rules; no double-claim).
- Flag the **governance** expectation: a suitably qualified company officer must review and
  approve the registration (do not fully defer to the adviser); keep contemporaneous,
  segregated R&D expense records.
