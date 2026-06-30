# Australian R&D Tax Incentive (R&DTI) claim skill

A self-contained [Claude Code](https://docs.claude.com/en/docs/claude-code) /
Claude Agent **skill** that helps a software or AI company prepare its **Australian Research
& Development Tax Incentive** claim documentation for a financial year, directly from the
evidence already in its code repository.

Given a repo, it guides you through producing, for one income year:

- the two **AusIndustry "Projects and activities" CSVs** (core + supporting activities),
  ready to paste into the online form;
- a markdown **summary per Core R&D activity** (hypothesis → technical unknown →
  established-science basis & prior-art → systematic progression → new knowledge → evidence);
- a **supporting-activities** write-up (with the dominant-purpose test) and an
  **evidence register** mapping each claim to a repo artifact;
- a **cross-validator** (`scripts/validate_forms.py`) that checks the CSVs.

It bakes in the **software-specific eligibility split** from **ATO Taxpayer Alert TA 2017/5**
and the **AusIndustry software development sector guide**: the *core experiments* are the
measurements and the mathematical modelling/simulation, while building and **testing** the
software is a *supporting* activity, not core R&D.

---

## ⚠️ Disclaimers — read first

- **This is not tax, legal, accounting or financial advice.** It is a documentation aid.
  Eligibility is **self-assessed** by the company. Have a **registered tax agent and/or R&D
  tax adviser** review the claim before you register with AusIndustry or lodge with the ATO.
- **Australia only.** The skill is scoped to the Australian R&DTI (Division 355 ITAA 1997,
  AusIndustry, the ATO, the 10-month registration deadline). It does **not** apply to any
  other jurisdiction.
- **Government guidance changes.** The copies of TA 2017/5 and the AusIndustry sector guide
  bundled under `references/guidance/sources/` are **point-in-time reference copies**. The
  skill re-checks the official URLs, but **you must verify the current official sources**
  yourself. Always treat the official ATO/business.gov.au pages as authoritative.
- **No warranty.** Provided "as is", without warranty of any kind. You are responsible for
  the accuracy and lawfulness of anything you lodge. The authors accept no liability.
- **It does not invent figures.** Expenditure amounts, dates and yes/no answers are left for
  you to confirm with your adviser; the skill only suggests.

---

## Install

This repository **is** the skill. Copy it into your project's skills folder:

```bash
# from the root of the project whose R&D you want to document
git clone https://github.com/cesarmestral/rdti_AU .claude/skills/rd-tax-incentive-au
rm -rf .claude/skills/rd-tax-incentive-au/.git   # optional: drop the nested git history
```

(Or copy the files into `.claude/skills/rd-tax-incentive-au/` by hand. The folder name can be
anything; the skill's `name` is `rd-tax-incentive-au`.)

## Use

**Start it with a brief.** Tell it, at minimum, the **project name**, the **income year**, and
the **Core and Supporting activities** you're claiming with the **keywords/scope** for each —
these are your own self-assessment and the skill will not invent them. For example:

> We're submitting the Australian R&D Tax Incentive claim for FY 01/07/2025–30/06/2026 for the
> project "Acme". Core activities: (1) … (2) … (3) …. Supporting activities: (1) Project
> Management (2) Product Management: … (3) Systems Architecture & Software Engineering: ….

In Claude Code, invoke it (e.g. `/rd-tax-incentive-au`) or just ask to "prepare the R&D Tax
Incentive claim". It will: scope the income year and your activities, check the government
guidance for updates, scaffold a per-year output folder, gather and verify evidence from your
repo, draft the summaries, generate and cross-validate the two CSVs, and report the items that
are not repo work (expenditure, dominant-purpose apportionment, governance review).

Validate the generated CSVs at any time:

```bash
python3 scripts/validate_forms.py <your-output-folder>/FY2026-27
```

## What's inside

```
SKILL.md                              the workflow Claude follows
scripts/validate_forms.py             CSV cross-validator (stdlib only; no dependencies)
references/
  eligibility-framework.md            the Division 355 s 355-25 / s 355-30 test
  csv-structure.md                    the AusIndustry form CSV schema
  evidence-gathering.md               repo-agnostic evidence discovery + the Core/Supporting split
  style.md                            writing conventions
  examples/                           two official AusIndustry hypothetical case studies (one with example form responses)
  guidance/
    form-guidance.md                  Core-activity field-by-field guidance
    supporting-form-guidance.md       Supporting-activity guidance + dominant-purpose test
    software-rd-guidance.md           the software Core/Supporting split (TA 2017/5 + sector guide)
    sources/                          verbatim reference copies of the two government sources
```

It is **project-agnostic**: it relies only on files inside this skill plus the target repo's
own evidence. It works for any number of activities. Python 3 with the standard library only.

## Scope: built for software, open to more

This skill has so far been **developed and tested primarily on a software / AI project**, and
the eligibility guidance it bundles is the **AusIndustry _Software development_ sector guide**
plus **ATO TA 2017/5** (the software-specific Core/Supporting split). The general workflow —
scope the year, gather repo evidence, draft per-activity summaries, generate and validate the
two CSVs — is sector-agnostic, but the worked examples and the Core/Supporting heuristics lean
on software.

A natural way to **contribute** is to **generalise it to the other AusIndustry sectors**. Each
has its own official sector guide; bundling that guidance (and a worked example) under
`references/guidance/` would let the skill serve those industries too:

- **Agrifood** — the highly integrated value chain spanning the full range of food and
  beverage related enterprises.
- **Biotechnology** — the subsectors of life sciences, industrial processing, agricultural and
  environment.
- **Built environment** — our human-made surroundings.
- **Energy** — generation, distribution, storage, transport and emerging technologies.
- **Manufacturing** — everything from fast-moving consumer goods to aerospace components.
- **Software development** — critical and impacting all sectors of our economy (the guide
  bundled here).

Official sector guides:
https://business.gov.au/grants-and-programs/research-and-development-tax-incentive/sector-guides-for-r-and-d-tax-incentive-applicants

## Government sources & attribution

The files under `references/guidance/sources/` reproduce Commonwealth of Australia
publications for reference:

- **ATO Taxpayer Alert TA 2017/5** — © Commonwealth of Australia (Australian Taxation Office).
  Source: https://www.ato.gov.au/law/view/document?docid=TPA/TA20175/NAT/ATO/00001
- **AusIndustry — Software development sector guide for the R&DTI** — © Commonwealth of
  Australia. Source: https://business.gov.au/grants-and-programs/research-and-development-tax-incentive/sector-guides-for-r-and-d-tax-incentive-applicants/software-development
- **AusIndustry — Hypothetical Machine Learning case study** — © Commonwealth of Australia.
  Source: https://business.gov.au/grants-and-programs/research-and-development-tax-incentive/sector-guides-for-r-and-d-tax-incentive-applicants/software-development/hypothetical-machine-learning-case-study
- **AusIndustry — Hypothetical case study: Far Side** — © Commonwealth of Australia.
  Source: https://business.gov.au/grants-and-programs/research-and-development-tax-incentive/sector-guides-for-r-and-d-tax-incentive-applicants/software-development/hypothetical-case-study---far-side

This material is generally made available by the Commonwealth under **CC BY 4.0**; it is
included here unmodified-in-substance and attributed to its source. It is **not** covered by
this repository's licence and remains the property of the Commonwealth of Australia. Refer to
the official pages for the authoritative, current text.

## Licence

The skill's **own** content (SKILL.md, scripts, and the `references/*` files authored for this
project) is released under the **MIT Licence** — see [LICENSE](LICENSE). The bundled
government sources are excepted as noted above.

## Star history

[![Star History Chart](https://api.star-history.com/svg?repos=cesarmestral/rdti_AU&type=Date)](https://star-history.com/#cesarmestral/rdti_AU&Date)
