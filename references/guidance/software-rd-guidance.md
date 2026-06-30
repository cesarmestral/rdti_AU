# Software-development R&D: eligibility guidance & our Core/Supporting split

Reference notes for completing and defending this claim, drawn from the authoritative
sources:

- **ATO Taxpayer Alert TA 2017/5: *Claiming the R&D Tax Incentive for software development
  activities*** (ato.gov.au, docid `TPA/TA20175/NAT/ATO/00001`).
- **AusIndustry, Software development sector guide for the R&D Tax Incentive**
  (business.gov.au), and the related **AI-related activities and the R&DTI** page.
- The legislative criteria in **ss 355-25 and 355-30 ITAA 1997** and the **Guide to
  Interpretation**.

> Verbatim transcriptions of the two primary sources are bundled alongside this file
> (`sources/TA-2017-5.md`, `sources/ausindustry-software-sector-guide.md`), each carrying its
> source URL in the header. Re-fetch from those URLs (see SKILL.md Step 2) to check for
> updates.

This guidance is **load-bearing for how we describe our activities.** Software is the most
heavily scrutinised category in the programme. The points below shape why our **Core**
activities are framed around experiments (benchmarks + mathematical modelling/simulation)
and why **software engineering (including all its testing) sits in Supporting**.

---

## 1. The core principle

Eligibility is assessed on **specific activities, not whole projects.** Building software
(even novel, complex, commercially valuable, AI-based software) is **not, by itself,
R&D.** A **core** R&D activity is an *experiment* (or set of experiments) carried out to
**generate new knowledge**, whose **outcome could not be known or determined in advance by
a competent professional**, based on **established science**, proceeding as a **systematic
progression of work**: *observation / literature & prior-art research → hypothesis →
experiment → results / evaluation → logical conclusions.*

TA 2017/5 is explicit: *"the application of a software development lifecycle does not
automatically mean that eligible experimental activities are taking place."* SDLC work is
"by definition systematic and can be iterative and cyclical and almost always involves
testing"; but that resemblance to the scientific method does **not** make it core R&D.

## 2. Routine software work that is generally NOT core R&D

Per the AusIndustry sector guide, applying existing knowledge, techniques, tools and
established practices with predictable outcomes does not qualify, regardless of
implementation complexity or commercial novelty. Examples: applying documented
configuration options; integrating third-party services/APIs per vendor docs; assembling
UIs from known components/frameworks; building dashboards with established patterns;
migrating data with known tools; routine debugging and bug-fixing.

### Testing: the specific trap (TA 2017/5)

TA 2017/5 calls out that **routine testing steps are frequently, and incorrectly, claimed
as core R&D.** These are **not eligible as core R&D unless there is evidence they are being
done as experiments to test a specific technical hypothesis**; otherwise they may be
**supporting** activities only:

- Bug testing
- Beta testing
- System testing
- **Requirements testing**
- **User Acceptance Testing**
- Data mapping and data migration testing
- Testing the efficiency of algorithms **already known to work**
- Testing websites in operation by measuring the number of hits

> **Position:** automated unit/integration/system/acceptance test suites verify that the
> *implemented software* was built correctly. They are a **supporting** activity, not core
> experiments. They appear in the Core write-ups only as *corroborating verification that the
> apparatus behaves as the experiment's design requires*, explicitly labelled as such.

## 3. Why activities are found ineligible (TA 2017/5: avoid these)

- **Whole-of-project registration**: registering a software project (e.g. "develop and
  roll out a new online customer platform") as a single eligible R&D activity, without
  distinguishing eligible experiments from ineligible work.
- **No substantial purpose of generating new knowledge.**
- **No hypothesis / experiment**: activities not undertaken to prove or disprove a
  technical hypothesis.
- **No clearly identified technical uncertainty**: complexity and risk are not the same
  as a specific technical knowledge gap.
- **Business/commercial/economic or project-management risk mistaken for technical risk**
  (TA's example: a bank's mobile app whose delivery is certain on current knowledge; the
  risk that customers won't adopt it is commercial, not technical → not eligible).
- **Off-the-shelf purchase + modification** to integrate into the existing environment:
  applying existing knowledge, not generating new knowledge.
- **Supporting activities not directly related** to (or lacking the dominant purpose of
  supporting) the experiments.

## 4. What a core R&D activity MUST contain

1. **Unknown outcome / technical hurdle**: a problem that existing tools, methods or
   techniques cannot resolve, *even for experienced professionals worldwide*.
2. **Hypothesis**: a proposed solution with a technical rationale, tested despite genuine
   uncertainty about success.
3. **Systematic progression**: records of the prior-art search, experiment design, what
   was tested and how, the data/results, the analysis, the conclusions, and the failed
   attempts and why they failed.

## 5. Software activity exclusions (s 355-25(2) + Guide to Interpretation)

Excluded from being **core** activities (may still be **supporting**):

- **Internal-administration software**: developing/modifying/customising software for the
  *dominant purpose* of internal administration by the developer or a connected/affiliate
  entity. *(Check this: if your software is an external product or the experimental
  apparatus rather than internal-administration software, this exclusion does not apply.)*
- Research in **social sciences, arts or humanities**.
- **Management studies or efficiency surveys.**
- Activities to **comply with statutory requirements or standards**.
- **Reproducing** a commercial product/process from existing plans, blueprints or publicly
  available information.

## 6. Expenditure cautions (TA 2017/5)

For the R&D schedule (compiled separately with the adviser), note the ATO's expenditure
concerns:

- Cannot claim expenditure on **acquiring, or the right to use, technology**.
- Exclude amounts **not incurred on eligible R&D activities** (e.g. production costs of
  software sold to market in the ordinary course of business).
- **Apportion reasonably** between R&D and ineligible business activities; don't sweep in
  overheads (advertising/sales) or over-allocate overhead to R&D.
- Watch **"conducted for" another entity** / **at-risk** rules; if the work is recompensed
  under a contract, the expenditure may not be claimable/at risk.
- **No double-claiming** (notional deduction *and* ordinary deduction).

## 7. Corporate governance & records (TA 2017/5)

- A **suitably qualified company officer/employee who understands the activities must
  review and approve** the registration and claim; do **not** fully defer this to external
  advisors without checking their understanding matches the company's.
- Keep **contemporaneous** records that **segregate R&D expenses** from other expenses.
- Registration alone does **not** make an activity eligible; the ATO/AusIndustry may review
  after registration. Penalties apply for incorrect claims (reduced by voluntary
  disclosure); promoter-penalty and Tax Practitioners Board consequences can apply to
  advisers.

## 8. Record-keeping: what evidences each requirement (AusIndustry sector guide)

It is the **content** of the records, not their format, that matters.

| Eligibility requirement | Records that demonstrate it (examples) | Where these typically live in a repo |
|---|---|---|
| **Outcome couldn't be known in advance** (a technical hurdle existed) | The specific technical hurdle; failed attempts and why they failed; limitations of existing tools/methods and why they couldn't resolve it; alternatives researched/assessed; the proposed solution + technical rationale. Captured in issue trackers, forum/Q&A threads, technical reports, research/meeting notes, comparison tables, expert correspondence. | prior-art / literature studies; design and formal-analysis docs; the founding research that frames the unknown; the per-activity "technical unknowns" and "prior-art" sections |
| **Systematic progression** (hypothesis → experiment → observation → evaluation → conclusion) | Experiment planning/prep; what was tested and how; data/results, analysis and conclusions. Captured in spike/investigation tickets, design notes, ADRs, test plans & outputs, logs, dashboards, performance/scenario graphs, minutes. | the measurement/benchmark result data + its methodology; the model/simulation and its outputs (e.g. parameter-sweep plots); the per-activity "systematic progression" section |
| **Purpose of generating new knowledge** | Meeting notes / reviews identifying the need to run experiments. | planning docs; spec/requirements records |
| **Supporting activity directly related to a core activity** | How the activity supports refining the hypothesis, running experiments, gathering/evaluating results, or drawing conclusions. | the supporting-activities write-up (each activity's nexus); the evidence register |

## 9. How to apply the split to your claim (illustrative)

Register the **experiments** (not the software project) as Core, and put the engineering
(and its testing) in Supporting. A generic software/AI example of the split:

| | Activity (example) | Why here |
|---|---|---|
| **Core** | An algorithm/protocol design with an uncertain property | The **experiment is the design, mathematical modelling, formal analysis and simulation** of a behaviour that could not be known in advance. |
| **Core** | A quantitative model of a system | The **experiment is the mathematical modelling and simulation** that locates the quantity/threshold of interest. |
| **Core** | An ML/algorithmic capability claim | The **experiment is the measurement/benchmark** testing whether the approach beats an established baseline on a held-out task. |
| **Supporting** | Systems architecture & software engineering | Building the system that lets the experiments run, **and all unit / integration / system / requirements / acceptance testing of that software.** Verifies the apparatus works; it is *not* the core experiment. |
| **Supporting** | Project & product management | Coordination/control; and requirements/competitive/user research that defines and refines the experiments. |

### In practice for the write-ups

- **Lead each Core activity with the experiment** = the benchmark/measurement, the
  mathematical model, or the simulation. That is the "results" of the scientific method.
- **Do NOT cite test suites as the core experiment or its primary evidence.** They are a
  Supporting activity; cite them in Core write-ups only as corroborating verification,
  labelled as supporting software engineering.
- **One technical unknown per core activity**: don't bundle, and don't describe "the
  platform" as the R&D.

## 10. Do / Don't checklist

**Do**
- State the technical hurdle and *why existing methods/knowledge could not resolve it*.
- Show the prior-art/literature search and what it found.
- Make the hypothesis explicit and falsifiable.
- Point "experiment / results / conclusions" at the **benchmark and the modelling/
  simulation**.
- Record failed attempts and the reasoning that changed the approach.
- Have a qualified company officer review the registration; segregate R&D expenditure.

**Don't**
- Don't call coding, integration, debugging or **testing** (bug/beta/system/requirements/
  UAT/data-migration) a core R&D experiment unless it is genuinely a hypothesis-testing
  experiment.
- Don't register the whole software project, or "the platform", as Core.
- Don't over-group activities; one technical unknown per core activity.
- Don't rely on agile/waterfall methodology as if process = eligibility.
- Don't mistake commercial/adoption/project-management risk for technical uncertainty.
- Don't present "the test suite passes" as the experimental result.

---

*See also `form-guidance.md` (Core fields) and `supporting-form-guidance.md` (Supporting
fields incl. the dominant-purpose test). The per-activity write-ups apply this split: the
Core files lead with benchmark/modelling/simulation; software testing is owned by Supporting
activity S3. For AI-specific nuances, also consult the AusIndustry "AI-related activities
and the R&DTI" page.*
