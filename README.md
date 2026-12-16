# Several 2020–2024 "Bamboo Ceiling" Papers (*PNAS*, *JPSP*, *JAP*) Contain Manipulated Data, Undisclosed Exclusions, or False Reporting

> **Update (Dec 16, 2026):** On December 15, 2026, Jackson G. Lu and Michael W. Morris posted a [public response](https://web.archive.org/web/20261215230656/https://docs.google.com/document/d/1fYz8zCDp_RbbAH0WOzy0eYyQ8tADHTXZ/mobilebasic) and a token-restricted Zenodo archive (`10.5281/zenodo.25250546`). See **[`RESPONSE.md`](./RESPONSE.md)** for a rebuttal showing how their defenses are contradicted by their own code and published papers. We leave the original audit below intact as a record (with only the title updated for precision). Their December 15 response supplied the previously missing `Spring 2018` Study 5 election data, a quoted excerpt from a January 2022 *PNAS* revision letter for `2022 PNAS` Studies 4–5, and a screenshot of a pre-October 30, 2019 manuscript draft.
>
> **Update (Dec 13, 2026):** The authors' 2020 *PNAS* OSF repository ([`osf.io/gnfwp`](https://osf.io/gnfwp/)) was made private on December 13, 2026 after being public since December 13, 2019 ([Wayback API record](https://web.archive.org/web/20261212020130/https://api.osf.io/v2/nodes/gnfwp/)). This repo does not mirror their zip file (`tgak4`, 135,484 bytes). Its original checksums are archived in OSF's [Dec 11, 2026 file metadata](https://web.archive.org/web/20261211134915/https://api.osf.io/v2/files/5df3e886f7ca8e000a9943ce/):
> - **SHA-256:** `89443ffc9e5d32db9b495831275d66c163c210832ffca3d7a13f2e38f2290639`
> - **MD5:** `aa0252977da23e184c3e9b8a640d0ade`

In 2020, Jackson G. Lu, Richard E. Nisbett, and Michael W. Morris published a *PNAS* paper claiming to explain the "bamboo ceiling"—why East Asians are underrepresented in U.S. leadership while South Asians often reach top roles. Their answer was that East Asians are culturally less assertive. Covered across *The Economist*, *The New York Times*, *Harvard Business Review*, and *Financial Times*, the paper was named a finalist for the Responsible Research in Management Award and launched a flagship series across *PNAS* (2020, 2022), *JPSP* (2022), and *JAP* (2024)—shaping corporate DEI programs, leadership training, and business-school discussions around the premise that the barrier is cultural assertiveness.

Yet every flagship paper in this "bamboo ceiling" series breaks down inside the authors' own files and admissions.

---

*Note: Each paper in this series bundles multiple numbered sub-studies, restarting at Study 1 in each new paper—for example, `2020 PNAS, Study 5` and `2022 PNAS, Study 5` are two different datasets in two different papers. Throughout this audit, we refer to each sub-study as `Year Journal, Study X` using the authors' exact labels so every claim can be verified directly against the published text and OSF files.*

## 1. Discreetly Flipping Prejudice Scores (`2020 PNAS, Study 6a`)

The flagship 2020 *PNAS* paper contains nine sub-studies. To rule out racial prejudice as the reason East Asians trail South Asians in leadership, `2020 PNAS, Study 6a` (pp. 4596–4597) surveyed 470 Fall 2019 Columbia MBA students on two 7-point items (`1 = strongly disagree` to `7 = strongly agree`): *"Sometimes I am treated unfairly because of my ethnicity"* and *"I often experience discrimination because of my ethnicity."* The published paper reports that South Asians (`3.87`) experienced significantly more prejudice than East Asians (`3.33`, $t(140) = 2.18, P = 0.031$)—concluding that *"prejudice is unlikely to be the main reason."*

However, the authors' public Open Science Framework (OSF) upload (`osf.io/gnfwp`) includes `Study 6a/.Rhistory`, an automatic command log recording how the published spreadsheet was built from the raw Columbia file (`LEAD Master Data 20191113.csv`). Verbatim excerpt from lines `183–189` (preceded by earlier attempts at lines `50–56`, `78–79`, `100–101`, and `155–156`):

```r
F2019$Prejudice_1 <- F2019$Discrimination_1
F2019$Prejudice_2 <- F2019$Discrimination_2
F2019$Prejudice_1 <- ifelse(F2019$Ethnicity == "East Asian" | F2019$Ethnicity == "South Asian", 8 - F2019$Prejudice_1, F2019$Prejudice_1)
F2019$Prejudice_2 <- ifelse(F2019$Ethnicity == "East Asian" | F2019$Ethnicity == "South Asian", 8 - F2019$Prejudice_2, F2019$Prejudice_2)
F2019$Age <- F2019$AgeFinal
MBA_sub <- subset(F2019, select=c("Ethnicity", "Prejudice_1", "Prejudice_2", "Age", "Male", "US_Born", "SES"))
write.csv(MBA_sub, file="Study 6a Self-Reported Prejudice.csv", na = "", row.names = FALSE)
```

**What those lines do:** On a 1-to-7 scale, subtracting a score from 8 (`8 - x`) reverses every answer (`7` becomes `1`, `5` becomes `3`, `4.67` becomes `3.33`). Even though all 470 students came from the exact same two survey columns (`Discrimination_1` and `Discrimination_2`), the `ifelse` lines apply `8 - x` **exclusively to East Asian and South Asian respondents**—leaving `White`, `Black`, `Latino`, and `Other` (which lines 173–174 populate with `Central Asian` and `Southeast Asian`) untouched. That reversal was baked into the exported CSV and omitted completely from both the public analysis script (`Study 6a Self-Reported Prejudice.R`) and the published paper.

- **In the raw data, the result ran in the opposite direction:** Before `8 - x`, East Asians (`4.67`) reported significantly more prejudice than South Asians (`4.13`, $t(140) = -2.18, p = 0.031$). Applying `8 - x` to both groups flipped their averages across the midpoint `4.0` (`4.67 → 3.33` and `4.13 → 3.87`), **reversing the statistically significant result from East Asians experiencing more prejudice ($p = 0.031$) to South Asians experiencing more prejudice ($p = 0.031$)**.

- **Could this have been a fix for a survey-software bug?** Beyond the implausibility of the survey platform (Qualtrics) showing a backwards scale *only* to the exact two groups the paper compares—while leaving White, Black, Latino, and even Central and Southeast Asian students from the same survey question untouched—the data itself rules that defense out. Across every un-flipped group—from the lowest-prejudice group (White) to the highest (Black), plus Latino and Other ($n = 328$ total)—students consistently scored lower on `Prejudice_1` than on `Prejudice_2` (by `-0.41` points on average, $p = 1.27 \times 10^{-10}$). Subtracting scores from 8 (`8 - x`) reverses the sign of that difference. So if Qualtrics had shown East and South Asians a backwards scale, applying `8 - x` would have restored the same `Prejudice_1 < Prejudice_2` pattern seen in every other group. Instead, in the published file, **only** East Asians (`+0.59`) and South Asians (`+0.48`) flip to the opposite sign ($p = 1.12 \times 10^{-12}$)—and undoing `8 - x` makes them statistically indistinguishable from everyone else ($p = 0.282$).

![Study 6a Undisclosed 8 - x Scale Inversion Reversed the Prejudice Finding](charts/chart1_study6a_scale_flip.png)

### How the Timing Strengthens the Case

A natural question is why the authors could not simply report the un-flipped result—that East Asians faced *both* lower assertiveness and higher prejudice. There are clear strategic reasons why reporting the un-flipped `2020 PNAS, Study 6a` result (East Asians `4.67` > South Asians `4.13`, $p = 0.031$) created a major problem for the paper:

- **It exposes a confounder across Studies 1–5:** None of `2020 PNAS`, Studies 1–5 measured or controlled for racial prejudice (p. 4596). If East Asians in that exact MBA program actually experienced significantly more ethnic discrimination than South Asians, discrimination could explain why they won fewer leadership roles and received lower peer ratings—directly undercutting the findings reported in those earlier studies.
- **It directly contradicts `2020 PNAS, Study 6b`:** `2020 PNAS, Study 6b`—a 20-cent online TurkPrime survey of 339 non-Asian Americans asked how comfortable they would be interacting with East vs. South Asian Americans (for example, as a neighbor or coworker)—reported significantly greater prejudice toward South Asians ($P < 0.001$). Reporting the un-flipped `Study 6a` result would have left the paper's two prejudice studies contradicting each other, breaking the *"assertiveness, not prejudice"* conclusion.

The dates stamped into the paper and `Study 6a/.Rhistory` show when `Study 6a` entered the manuscript. The paper was published through *PNAS*'s **Contributed Track**, where National Academy member Richard E. Nisbett selected his own reviewers, collected their feedback, and then submitted the finalized package:

- **Oct 9, 2019:** `2020 PNAS, Study 6b` data collected (`20191009 6 Groups Individually...csv`, line `224`)—the online TurkPrime survey finding greater prejudice toward South Asians ($P < 0.001$).
- **Oct 30, 2019:** Draft sent to Nisbett's selected *PNAS* reviewers (p. 4590).
- **Nov 13, 2019:** Two weeks into review, the Fall 2019 Columbia MBA dataset is exported (`LEAD Master Data 20191113.csv`, line `1`)—adding `Study 6a` from the same business school as Studies 4 and 5, only for the un-flipped MBA data to contradict `Study 6b` (`EA 4.67 > SA 4.13`, $p = 0.031$).
- **Dec 13, 2019:** Final manuscript submitted to *PNAS* (p. 4590) and public OSF archive packaged—after `Study 6a/.Rhistory` records multiple runs constructing the `8 - x` filter exclusively for East and South Asians (lines `50–56`, `100–101`, `155–156`, `185–186`), saving the flipped numbers into the CSV, and omitting `8 - x` from the public R script.

---

## 2. Deliberately Dropping an Inconvenient Semester (`2020 PNAS, Study 5`)

`2020 PNAS, Study 5` tracked MBA leadership elections across nine cohorts at Columbia Business School, labeled sequentially as `A` through `I` in the public OSF dataset (`Study 5 MBA Leader Election.csv`, `Semester` column). Inside the public OSF archive (`osf.io/gnfwp`), six uploaded `.Rhistory` logs record how those datasets were built. Verbatim excerpt from `Study 4/.Rhistory` (lines `229–232`):

```r
MBA <- subset(MBA, Semester_LEAD %in% c("Spring 2014","Fall 2014","Spring 2015","Fall 2015","Spring 2016","Fall 2016","Spring 2017","Fall 2017","Spring 2018","Fall 2018","Spring 2019"))
length(table(MBA$Semester_LEAD))
MBA <- subset(MBA, Semester_LEAD != "Spring 2018")
# Better without Spring 2018
```

**What those lines do:** The first line loads all 11 consecutive semesters from the Columbia dataset; the third line (`!= "Spring 2018"`) deletes `Spring 2018`; and `# Better without Spring 2018` is the authors' own verbatim comment.

- **An unreported gap inside sequential labels `A–I`:** `2020 PNAS, Study 5` keeps `Spring 2014` through `Fall 2017` (`A–H`), drops `Spring 2018`, keeps the *later* semester `Fall 2018` (`I`), and relabels the remaining cohorts sequentially `A–I` in the OSF file (`Study 4/.Rhistory`, lines `238–248`)—leaving no visible gap and zero mention of the missing semester in print.
- **Why was `Spring 2018` used in the authors' other studies, but dropped here?** Nothing was inherently wrong with the `Spring 2018` dataset: all $n = 203$ students were kept intact in **`2020 PNAS, Study 4`** (the paper's MBA leader-nomination study, `Semester D`) and reused *again* two years later in **`2022 PNAS, Study 5`** (p. 8). What set `Spring 2018` apart was that it produced unfavorable results for the authors' thesis. In `2020 PNAS, Study 4`, East Asians earned their highest average leadership nominations of any semester (`2.38` in `Spring 2018`, compared to East Asians' own averages of `0.83` in `Fall 2016`, `0.37` in `Spring 2017`, and `1.82` in `Fall 2017`), and the gap between East Asians and South Asians was statistically insignificant (Welch $p = 0.207$). Because `Spring 2018` was deleted before `2020 PNAS, Study 5`'s public spreadsheet was saved, those students' election results are completely missing from the OSF archive. Independent analysts therefore cannot re-run `Study 5` with `Spring 2018` restored—though the authors' own note (`# Better without Spring 2018`) indicates that dropping it improved the published result.
- **It directly broke `Study 5`'s own preregistration (`k98ey`):** A preregistration locks in hypotheses and sample rules *before* researchers analyze the data, preventing post-hoc tailoring. On p. 4596, `2020 PNAS, Study 5` advertises that it was preregistered ([aspredicted.org/k98ey.pdf](https://aspredicted.org/k98ey.pdf), archived in `prereg/`, timestamped **June 8, 2019**—a year after `Spring 2018` ended). That preregistration explicitly committed to *"analyze all available data provided by the MBA office"* (Question 7) with *"NA"* exclusion rules (Question 6). Yet when assembling the final dataset in `Study 4/.Rhistory` before the **December 13, 2019** submission, `Spring 2018` was dropped anyway—with zero mention of the excluded cohort or the broken preregistration.

![Outcome-Dependent Cohort Exclusion: Unreported Spring 2018 Gap](charts/chart2_cherrypicked_spring2018.png)

---

## 3. A False Non-Reuse Claim and Recycling One Cohort Four Times (`2020–2024`)

On page 242 of `2024 JAP` (under *Transparency and Openness*), Lu states verbatim:

> ***"The data have not been used in previous publications."***

**That statement is false—in fact, this exact Columbia MBA cohort had already been published three times before by Lu and his collaborators.** Cross-checking `2024 JAP, Study 1` ($N = 774$, 11 sections; pp. 242–243) against two consecutive semesters in `2020 PNAS, Study 5` (`567 + 207 = 774` students in `Sem F` and `Sem G`) and pooled `2022 JPSP, Studies 2–3` (`3 + 8 = 11` sections) matches across **19 published statistics**: exact sample size (`774`), exact number of sections (`11`), average age (`28.05 [SD 2.59]` vs. `28.04 [SD 2.57]`), male share (`61.2%` vs. `61.37%`) and US-born share (`49.0%` vs. `48.84%`), all 6 ethnic shares (within `0.00–0.35` percentage points, i.e., 0–3 students), all 6 demographic correlations (within `0.00–0.013`), pooled `2022 JPSP` GMAT/GRE Verbal (`89.68` vs. `89.69`), and pooled `2022 JPSP` leader nominations (`3.54` vs. `3.59`).

Journals require these disclosures so reviewers and readers know whether a paper provides fresh evidence or re-analyzes an existing sample. Not only is the p. 242 statement false, republishing previously published data without acknowledgment directly violates **APA Ethical Standard 8.13** (*Duplicate Publication of Data*), which binds APA journals like *JPSP* and *JAP*. In total, this single Columbia MBA class year (`Fall 2016 + Spring 2017`) was published **four times across three flagship journals** with zero cross-paper notice *(the small 4–7 student differences across papers happen because a few students left certain survey questions blank, leading to exclusion in some studies and not others)*:

1. **`2020 PNAS, Study 4`** (`Sem A` [$n = 563$] + `Sem B` [$n = 201$]).
2. **`2020 PNAS, Study 5`** (`Sem F` [$n = 567$] + `Sem G` [$n = 207$]).
3. **`2022 JPSP, Studies 2–3`**: `Study 2` ($N = 202$, Table 4, p. 969) and `Study 3` ($N = 560$, Table 8, p. 973) match `2020 PNAS, Study 5`'s `Sem G` and `Sem F` across all shared variables (9 in Study 2, 10 in Study 3—assertiveness, age, gender, SES, all five Big Five TIPI traits, plus leader elections in Study 3—within `0.00–0.03`), with zero overlap disclosure.
4. **`2024 JAP, Study 1`** ($N = 774$): Published a fourth time alongside the false non-reuse statement on p. 242.

*(Exact row-by-row matching across all 18 shared variables confirms that 1,320 of the 1,523 students in `2020 PNAS, Study 4` [86.7%—all of `Sem A, B, C`] appear verbatim inside `2020 PNAS, Study 5` [`Sem F, G, H`]. Because `2020 PNAS` sums both studies without subtracting that overlap, its printed headline total `n = 11,030` double-counts 1,320 people.)*

---

## 4. Post-Submission "Preregistrations" and a Failed Primary Test (`2022 PNAS, Studies 4–5`)

In `2022 PNAS`, the authors argued that East Asian students participated more and performed better when classes shifted onto Zoom during COVID-19—labeling both MBA Zoom studies (`2022 PNAS, Studies 4–5`) `"(preregistered)"` in Table 1 (p. 4) and calling them *"two preregistered studies"* in the General Discussion (p. 9). Three breaches stand out in the primary record:

1. **Both "preregistrations" were created 72–73 days *after* the paper was submitted to *PNAS*:** *PNAS* received the manuscript on **October 4, 2021** (p. 1). Yet AsPredicted's immutable server timestamps show that the preregistration for `2022 PNAS, Study 5` ([`8DZ_RTR`](https://aspredicted.org/blind.php?x=8DZ_RTR), `#83343`) was created on **December 15, 2021 (+72 days)** and the preregistration for `2022 PNAS, Study 4` ([`LJS_R1P`](https://aspredicted.org/blind.php?x=LJS_R1P), `#83453`) was created on **December 16, 2021 (+73 days)**—more than two months after the paper was submitted (both archived in `prereg/`). Even if reviewers requested `Studies 4–5` during peer review, the authors checked *"We have already collected some data"* on both forms without ever stating—as AsPredicted requires for archival data—that they had not already viewed or analyzed it, defeating the point of labeling the studies `"(preregistered)"`.
2. **Two completed COVID semesters were dropped despite preregistering `"full cohorts"`:** `2022 PNAS, Study 5` compared in-person classes against online Zoom classes during the pandemic. Although `2022 PNAS` Footnote `§` (p. 8) disclosed excluding `Spring 2020` (mid-semester switch) and `Fall 2020` (hybrid format)—leaving only `Spring 2021` online—the authors wrote `8DZ_RTR` in **December 2021** (a full year *after* Fall 2020 ended) yet still preregistered *"full cohorts"* in Question 7 with zero mention of those exclusions.
3. **The primary test was reported as confirmed despite failing statistical significance (`P = 0.091`):** Even after dropping those two semesters, the authors' own printed results on p. 8 for `2022 PNAS, Study 5`'s primary test—whether moving to Zoom narrowed the East Asian grade gap—failed statistical significance (`P = 0.078` without controls; **`P = 0.091`** with controls—both above the standard `0.05` threshold). Yet `Study 5`'s Discussion (p. 8) reports unqualified confirmation—stating that *"these findings converge with study 4's findings and provide further evidence that online classrooms can mitigate EAs' underperformance in social courses"*—echoed without caveat in the Abstract and Table 1.

---

## Papers Audited

- **`2020 PNAS`:** Lu, J. G., Nisbett, R. E., & Morris, M. W. (2020). *PNAS*, 117(9), 4590–4600. DOI: `10.1073/pnas.1918896117`
- **`2022 PNAS`:** Lu, J. G., Nisbett, R. E., & Morris, M. W. (2022). *PNAS*, 119(13), e2118244119. DOI: `10.1073/pnas.2118244119`
- **`2022 JPSP`:** Lu, J. G. (2022). *Journal of Personality and Social Psychology*, 122(6), 959–982. DOI: `10.1037/pspa0000292`
- **`2024 JAP`:** Lu, J. G. (2024). *Journal of Applied Psychology*, 109(2), 238–256. DOI: `10.1037/apl0001135`

## Repository Contents

All primary records referenced above can be verified against the authors' 2020 *PNAS* OSF archive ([`osf.io/gnfwp`](https://osf.io/gnfwp/), currently private; pass a local copy via `--osf-zip` or `--osf-dir`), the archived AsPredicted PDFs in `prereg/`, and the standalone script in `scripts/` (run `python3 scripts/verify_audit.py`):

```text
bamboo-ceiling-audit/
├── README.md                                  # Original forensic audit (frozen record)
├── RESPONSE.md                                # Rebuttal to the authors' Dec 15 response
├── charts/
│   ├── chart1_study6a_scale_flip.png          # Study 6a raw vs. flipped scores
│   ├── chart2_cherrypicked_spring2018.png     # Study 4 Spring 2018 cohort (original audit)
│   └── chart_jap2024_timeline_flip.png        # 2024 JAP Study 1 reversed survey timeline (RESPONSE.md)
├── prereg/
│   ├── pnas2020_study5_k98ey_official.pdf     # Archived AsPredicted PDF (2020 PNAS, Study 5)
│   ├── pnas2022_study4_LJS_R1P_official.pdf   # Archived AsPredicted PDF (2022 PNAS, Study 4)
│   └── pnas2022_study5_8DZ_RTR_official.pdf   # Archived AsPredicted PDF (2022 PNAS, Study 5)
└── scripts/
    └── verify_audit.py                        # Reproduces Sections 1–3 from osf.io/gnfwp (or --osf-zip / --osf-dir)
```
