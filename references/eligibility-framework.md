# Eligibility framework (Australian R&DTI, Division 355 ITAA 1997)

The legal test applied to every claim. The whole pack is organised so each activity can be
assessed independently against these elements. (Authoritative wording: ss 355-25 / 355-30
ITAA 1997 and the AusIndustry Guide to Interpretation; see the URLs in SKILL.md Step 2.)

## Core R&D activities (s 355-25)

A **core R&D activity** is an experimental activity:

- **(a)** whose outcome **cannot be known or determined in advance** on the basis of current
  knowledge, information or experience, but can only be determined by applying a **systematic
  progression of work** that:
  - **(i)** is based on principles of **established science**; and
  - **(ii)** proceeds from **hypothesis to experiment, observation and evaluation, and leads
    to logical conclusions**; and
- **(b)** that is conducted **for the purpose of generating new knowledge** (including new or
  improved materials, products, devices, processes or services).

Structure each Core activity write-up against exactly these elements:
**Hypothesis → Technical unknown (why the outcome was not knowable in advance) →
Established-science basis & prior-art search → Systematic progression of work
(experiment, observation, evaluation, conclusions) → New knowledge generated → Evidence.**

## Supporting R&D activities (s 355-30)

A **supporting R&D activity** is an activity **directly related to** a core R&D activity.
Where an activity either produces (or is directly related to producing) goods or services,
or is one of the activities excluded from being a core activity, it is a supporting activity
only if it is undertaken **for the dominant purpose of** supporting core R&D activities.
Document each supporting activity's **direct-relationship / dominant-purpose nexus** to the
core activities it supports.

## The software context (the load-bearing split)

For software-heavy claims, the **core R&D experiments are not the software itself**: they are
the **measurements and the mathematical modelling/simulation** that resolve genuine technical
and theoretical unknowns. The work of **building** that software, and of **testing** it
(unit, integration, system, requirements and acceptance tests), is a **Supporting** activity,
not core R&D; routine configuration / known-solution engineering is not claimed at all. This
deliberate split follows the AusIndustry software sector guide and ATO Taxpayer Alert
TA 2017/5. The reasoning, the routine-testing list, and a do/don't checklist are in
`guidance/software-rd-guidance.md` (bundled), backed by the verbatim sources in
`guidance/sources/`.
