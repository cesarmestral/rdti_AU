# AusIndustry Application: Supporting R&D Activity: Field Guidance

Reference guidance for completing the **Supporting R&D activity** fields of the R&D Tax
Incentive registration form, transcribed from the AusIndustry application form. Use it
alongside the fillable template `supporting-activities-form.csv` (one column per
supporting activity) and the narrative draft in `supporting-activities.md`.

> External references cited by the form: the **R&D Tax Incentive Guide to Interpretation**
> and the **Application Guidance** on business.gov.au. Confirm current versions at lodgement.

**How to use this with our drafts.** Each long-text field maps to a part of
`supporting-activities.md`:

| Form field | Draft source (per supporting activity) |
|---|---|
| Briefly describe this supporting R&D activity | `S-N → Description` |
| How did it directly support the core R&D activities? | `S-N → Direct-relationship / dominant-purpose nexus` |
| What evidence did the company keep? | `S-N → Evidence` + `evidence-register.md` §4 |

---

## 0. The legislative test (s 355-30 ITAA 1997)

> **(1)** Supporting R&D activities are activities **directly related to** core R&D
> activities.
> **(2)** However, if an activity:
> &nbsp;&nbsp;**(a)** is an activity referred to in s 355-25(2) (an **excluded** core
> activity); or
> &nbsp;&nbsp;**(b)** **produces goods or services**; or
> &nbsp;&nbsp;**(c)** is **directly related to producing goods or services**;
> the activity is a supporting R&D activity **only if it is undertaken for the
> *dominant purpose* of supporting core R&D activities.**

**Overseas supporting R&D activities:** if any supporting R&D activity is conducted
overseas, you must have an **overseas finding** under s 28C of the *Industry Research &
Development Act 1986*.

---

## 1. Name and description

### Name for this supporting R&D activity
If you have registered it before, **use the same name**.

### Briefly describe this supporting R&D activity (max 4000 chars)
Explain **what you did** within the supporting activity, including the **main actions or
steps** you took, so the **scope and timing** of the activity are clear.

---

## 2. Relationship to the core activities

### Which core R&D activities are supported?
Select **one or more** core R&D activities that this activity is **directly related to**.
Options are generated from the core activities added to the application. (For overseas
activities, you must also provide the claimed **Australian** core R&D activities, those
undertaken solely in Australia.)

### How did this supporting R&D activity directly support the core R&D activities? (max 4000 chars)
If the activity relates to multiple core R&D activities, explain the direct relationship
with **each** of them. You must identify the core R&D activity the supporting activity
directly relates to, **and** identify the relationship of the activity to the elements of
your **systematic progression of work**, i.e. describe how the activity supported any or
all of:

- the **development or refinement of a hypothesis**;
- the **conduct of an experiment**;
- the **observation and evaluation** of the results of an experiment; and/or
- the **drawing of subsequent logical conclusions**.

---

## 3. Who performed it / when / expenditure

### Who will this supporting R&D activity be performed by?
"**Others**" includes Research Service Providers (RSPs), Cooperative Research Centres
(CRCs), and entities undertaking activities **on behalf of** the R&D Company, but **not**
subsidiaries or other companies within a consolidated group.

- **Research Service Provider (RSP):** provides scientific/technical expertise and
  resources to perform R&D on behalf of other companies. Engaging an RSP lets a company
  claim the offset for eligible expenditure on registered R&D activities **even if** the
  total claim is below the usual **$20,000** expenditure threshold.
- **Cooperative Research Centre (CRC):** brings researchers, industry and government
  together for industry-led collaborative research.

### When was this supporting R&D activity conducted?
Start and end dates (month and year) must fall within **both** the related **project's**
dates **and** the **income period** for this application.

### Estimated expenditure (selected income period)
A reasonable estimate of expenditure on this supporting R&D activity for the income year
of registration, including expenditure by the company and **contracted** expenditure to
RSPs or CRCs (if any). Where the dominant-purpose test applies, claim only the portion
attributable to supporting the core R&D.

> **Repo note.** Expenditure figures are **not** in this repository. Compile them
> separately (payroll, contractors, cloud + LLM-inference costs) on a reasonable,
> documented apportionment basis. See `supporting-activities.md` → *Apportionment note*
> and `evidence-register.md` → *Record-keeping note*.

---

## 4. The dominant-purpose test

Three triggers require the activity to be undertaken for the **dominant purpose** of
supporting a core R&D activity:

### (a) Is it an excluded core R&D activity? (s 355-25(2))
Some activities are excluded from being core R&D activities; they cannot be registered as
core activities but **may** be supporting activities. If the activity **is** an excluded
core activity, it is only a supporting R&D activity if undertaken for the **dominant
purpose** of supporting core R&D activities.

### (b)/(c) Does it produce (or directly relate to producing) goods or services?
For supporting R&D activities that produce (or directly relate to producing) goods or
services, you must show you conduct them for the **dominant purpose** of supporting a core
R&D activity, **regardless of the scale of manufacture or the end user**, and regardless
of the terms of the services (including services provided to, or received from, another
entity).

> **Application note, S2 Product Management.** Some Product Management components
> (**competitive analysis** and **user interviews**) can be characterised as **market
> research**, which is an *excluded core activity* and relates to producing a service. They
> are claimable as a supporting activity **only** to the extent their **dominant purpose**
> is supporting the core R&D (defining and refining the experiments), not commercial/market
> positioning. Requirements research and specification writing that directly define the
> experiments are on firmer ground (directly related). Apportion or exclude any
> market-positioning portion, and keep evidence that the work was done to shape the
> experiments. Project Management (S1) and Systems Architecture & Software Engineering (S3)
> are directly-related supporting activities; apportion out any non-experimental
> (e.g. routine product-delivery) effort.

### What is dominant purpose?
Your **prevailing or most influential** purpose. Your **main** purpose for conducting the
activity must be to support a core R&D activity.

### How do I assess my dominant purpose?
Consider **all** of your purposes, then weigh the strength/importance of each against the
others. Consider:

- **how and when** you conduct the activity (or establish the need for it), usually when
  you plan or conduct your core R&D activity;
- what **other purposes** you have, and whether one of them is **more influential**;
- **how** you conduct the activity for the dominant purpose of supporting a core R&D
  activity: what it involves and why you need it to conduct an element of your systematic
  progression of work;
- whether the activity **goes beyond** what you would have conducted if you were **not**
  conducting your core R&D activities.

---

## 5. Evidence kept (max 4000 chars)

Describe the **type** of evidence you kept and **how** it demonstrates that this
supporting R&D activity **directly supported** the core R&D activity/ies. (For the
dominant-purpose triggers, the evidence should also support the dominant-purpose
conclusion.)

---

> **S3 owns the software work, including testing.** Building the platform and verifying it
> with automated/integration/system/acceptance test suites is the Systems Architecture &
> Software Engineering supporting activity, not a core experiment. See
> `software-rd-guidance.md` for the Core/Supporting split (AusIndustry software sector guide
> + ATO TA 2017/5).

## Scope note

This guidance and template cover the **Supporting R&D activity** fields. The **Core R&D
activity** fields are covered by `core-activities-form.csv` and `form-guidance.md` in this
folder. The **project-level** fields are a separate part of the form.
