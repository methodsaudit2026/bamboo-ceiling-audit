# Response to Lu & Morris

On December 15, 2026, Jackson G. Lu and Michael W. Morris [published a response](https://web.archive.org/web/20261215230656/https://docs.google.com/document/d/1fYz8zCDp_RbbAH0WOzy0eYyQ8tADHTXZ/mobilebasic) defending their "Bamboo Ceiling" research. **Their response leaves their position harder to defend than it was before.**

Before going into the new holes their response exposed, it is worth clarifying what they actually conceded beneath phrases like *"tenuous inferences"* and *"connect[ing] dots that are not there."* The authors admitted to **four sets of errors significant enough to require formal journal corrections**:

- **`2020 PNAS, Study 6a`:** Admitted the undisclosed `8 - x` reversal and stated they are contacting *PNAS* to correct Study 6a, flipping its result to East Asians reporting more experienced prejudice (`4.67` vs. `4.13`, $p = 0.031$). That clashes directly with Study 6b in the same paper, which found non-Asian Americans expressed more prejudice toward South Asians ($P < 0.001$) and was originally presented as *"[d]ovetailing with study 6a"* (p. 4597) to argue that *"prejudice is unlikely to be the main reason..."*
- **`2020 PNAS, Study 5`:** Admitted excluding `Spring 2018` without disclosure or justification (despite preregistration `k98ey` committing to analyze *"all available data"*) and stated they will report the omission to *PNAS*.
- **`2020 PNAS` undisclosed within-paper overlap (`Studies 4–5`):** Admitted that `1,320` MBA students (`86.7%` of Study 4) were also included in Study 5 without disclosure, presenting overlapping MBA cohorts as separate studies and inflating the paper's headline participant count, and stated they will report the overlap in their *PNAS* correction.
- **`2024 JAP, Study 1` & `2022 JPSP, Studies 2–3`:** Admitted that the same `Fall 2016 + Spring 2017` cohort appeared across `2020 PNAS`, `2022 JPSP`, and `2024 JAP`; conceded that `2024 JAP` p. 242's *"The data have not been used in previous publications"* claim was false because Lu *"did not track which MBA cohorts had been used in previous publications, and inadvertently pasted standard language into the Transparency and Openness section without verifying its accuracy"*; and stated they are contacting the journals to document the overlapping samples and measures.

More importantly, the explanations the authors put in writing on December 15 **do not hold up against their own files and published papers, while key records remain omitted, withheld, or gated**:

1. **`2020 PNAS, Study 6a`:** Their `.Rhistory` (*"exploratory analyses"*), East/South Asian subset, and *"same valence"* explanations are contradicted by the submission-day build log that exported the published CSV (which flipped only East and South Asians across three fresh reloads, starting before any subset existed) and by Study 6a's own published comparisons against un-flipped groups.
2. **`2024 JAP, Study 1`:** The authors now admit Study 1 uses the same `Fall 2016 + Spring 2017` dataset as `2020 PNAS` and `2022 JPSP`, yet the `2024 JAP` paper reverses when the peer-evaluation mediator and leader-nomination survey were collected to *"achieve temporal precedence"* (p. 242), and tells readers *"we did not collect social network data on ethnic homophily and urge future research to do so"* even though Lu analyzed those very factors from the same dataset two years earlier (Lu, 2022). In addition, the authors' newly quoted January 2022 revision letter describes `2022 PNAS, Studies 4–5` as *"two new datasets"* even though roughly 70% of Study 5's sample had already been published in `2020 PNAS`.
3. **Records removed, withheld, or gated by the authors:** Five `.Rhistory` logs containing zero personal identifiers (including `Study 6a/.Rhistory`) were omitted under a privacy rationale; the plain-text `.R` script cited to explain Study 6a was withheld as *"confidential"*; no position-title column was provided to verify their *"data-quality"* explanation for `# Better without Spring 2018`; and the new Zenodo deposit itself sits behind a revocable access token.

---

## 1. `2020 PNAS, Study 6a`: Why the Authors' Defenses for `8 - x` Fail

The authors offer two defenses for `8 - x`. First, they note that `.Rhistory` files can contain *"exploratory analyses, repeated commands, unsuccessful coding attempts, intermediate data-processing steps, and commands pertaining to entirely different studies."* Second, they suggest `8 - x` carried over by accident from an East/South Asian subset created for a correlation table, where prejudice was reverse-scored so *"all three core measures (i.e., assertiveness, leadership motivation, and experienced prejudice)"* shared the same valence (higher = more favorable).

Neither explanation fits `Study 6a/.Rhistory`. Look directly at lines `182–189`:

```r
F2019$SES <- 11 - F2019$Ladder_1 # Ladder in US
F2019$Prejudice_1 <- F2019$Discrimination_1
F2019$Prejudice_2 <- F2019$Discrimination_2
F2019$Prejudice_1 <- ifelse(F2019$Ethnicity == "East Asian" | F2019$Ethnicity == "South Asian", 8 - F2019$Prejudice_1, F2019$Prejudice_1)
F2019$Prejudice_2 <- ifelse(F2019$Ethnicity == "East Asian" | F2019$Ethnicity == "South Asian", 8 - F2019$Prejudice_2, F2019$Prejudice_2)
F2019$Age <- F2019$AgeFinal
MBA_sub <- subset(F2019, select=c("Ethnicity", "Prejudice_1", "Prejudice_2", "Age", "Male", "US_Born", "SES"))
write.csv(MBA_sub, file="Study 6a Self-Reported Prejudice.csv", na = "", row.names = FALSE)
```

**Why these lines rule out both defenses:**

- **These lines were not stray exploratory code:** Lines `182–189` select the seven published columns and run **`write.csv(MBA_sub, file="Study 6a Self-Reported Prejudice.csv", ...)`** (`L189`), saving the dataset uploaded to OSF (`2019-12-13 09:45:58`, the day the paper was contributed to *PNAS*) and used to print Study 6a's results.
- **The authors explicitly filtered a multi-ethnicity dataset to flip only East and South Asians:** On line `182`, when the authors genuinely reversed a scale's direction (`SES`, where the survey coded the top rung as `1` and bottom as `10`), they flipped all 470 students with one plain line (`11 - F2019$Ladder_1`). If the goal on lines `185–186` were simply to reverse prejudice's valence, whether on the full dataset or inside an East/South Asian-only subset, the analogous one-line formula (`8 - F2019$Prejudice_1`) would already do that. Instead, three lines below `SES`, they wrote an `ifelse` rule flipping **only** East Asians and South Asians while keeping White, Black, Latino, and Other students unchanged. Earlier in the log (`L50–56`, `L78–79`), that exact ethnicity-specific `ifelse` was built live across nine attempts on the full 470-student table, first targeting `"East Asian"` and `"South Asian"` separately before combining them, showing it was written directly on the full dataset rather than copied from a two-group subset.
- **The *"inadvertently carried forward"* subset timeline does not hold up:** First, no reversed scores carried over at all: `Study 6a/.Rhistory` reloads the raw, un-flipped Columbia spreadsheet (`LEAD Master Data 20191113.csv`) from scratch and runs the same East/South Asian `ifelse` and `write.csv` sequence three separate times (`L100–104`, `L155–159`, `L185–189`). Second, the only East/South Asian subset in `Study 6a/.Rhistory` (`L120`) was created *after* the first export (`L104`), so when the East/South Asian flip was first written and exported, there was no subset in the log for reversed scores to be *"inadvertently carried forward"* from, nor could any reversed scores from a separate withheld script carry over into a fresh reload of the raw Columbia CSV.
- **Their *"same valence"* explanation contradicts what they wrote in the paper:** The authors say `8 - x` was applied so higher scores meant *less* prejudice, matching *"assertiveness, leadership motivation, and experienced prejudice."* Yet even if higher scores had meant *less* prejudice, `South Asian 3.87 > East Asian 3.33` still meant East Asians experienced *more* prejudice, the opposite of what they wrote on p. 4597. It is hard to reconcile how the authors lost track of a valence reversal they say they chose to make, while printing those flipped East Asian (`3.33`) and South Asian (`3.87`) group means right alongside un-flipped White (`2.33`) and Black (`5.20`) means six times in the log (`L114, L163, L193, L207, L246, L253`) and reporting direct comparisons against those un-flipped groups (`2020 PNAS`, p. 4597).

---

## 2. `2024 JAP, Study 1`: Contradictions Beyond the "Inadvertently Pasted" Defense

In their response, the authors admitted that `2024 JAP, Study 1` uses the same `Fall 2016 + Spring 2017` Columbia MBA dataset already published across `2020 PNAS` (Studies 4–5) and `2022 JPSP` (Studies 2–3). To explain why p. 242 of `2024 JAP` falsely states *"The data have not been used in previous publications,"* they wrote that Lu *"did not track which MBA cohorts had been used in previous publications, and inadvertently pasted standard language into the Transparency and Openness section without verifying its accuracy."*

Beyond that admitted breakdown in research oversight, `2024 JAP` does not read as if `2020 PNAS` was simply forgotten: on p. 248, the paper directly compares the samples, writing that *"the methodology and MBA samples were similar to those of Lu et al.'s (2020) studies."* Describing an overlapping dataset as *"similar"* is hard to square with the claim that p. 242's non-reuse statement was merely an unverified copy-paste.

Better yet, the authors revealed a January 2022 revision letter to explain why `2022 PNAS, Studies 4–5` were preregistered during peer review (though neither archival form attested non-access), and ended up creating a larger problem: the letter tells *PNAS* editors they *"procured and analyzed two new datasets (Studies 4 and 5)."* Yet three of `2022 PNAS, Study 5`'s five semesters (`2018 spring`, `2018 fall`, and `2019 fall`; pp. 7–8) had already been published in `2020 PNAS` (Studies 4, 5, and 6a), accounting for roughly 70% of Study 5's sample. Neither `2022 PNAS` nor the December 15 response disclosed that overlap, meaning that the authors *inadvertently* shared evidence that presenting old data as new was neither a one-off mistake nor limited to a pasted boilerplate line.

Returning to `2024 JAP, Study 1`, admitting that it uses the same `Fall 2016 + Spring 2017` dataset leaves **two contradictions in `2024 JAP` that cannot be brushed aside as a copy-and-paste issue:**

### A. Reversed survey timeline on the same dataset

![2024 JAP Study 1 Reversed Survey Timeline](./charts/chart_jap2024_timeline_flip.png)

`2020 PNAS, Study 4` (p. 4595) places the peer evaluation *"[o]ne month after the leadership nomination survey,"* and `2022 JPSP, Studies 2–3` (Tables 3 & 7, reporting `Spring 2017` and `Fall 2016` separately) likewise specifies the **Leader Nomination survey** at **Week 1** and the **peer evaluation** at **Week 5**. However, on that same dataset, `2024 JAP, Study 1` (pp. 242–243) reverses the order, placing a peer evaluation at **Week 2** and shifting the **Leader Nomination survey** from **Week 1** to **Week 4**.

`2024 JAP` even goes so far as to cite this schedule as **Methodological Strength #5** (p. 242): *"Fifth, to achieve temporal precedence, we assessed our predictor (ethnicity), focal mediator (perceived creativity), parallel mediator (assertiveness), and the outcome variable (leadership emergence) at different points in time..."* It is hard to understand how the same dataset could be reported as collecting leader nominations at **Week 1** in `2020 PNAS` and `2022 JPSP`, yet at **Week 4** in `2024 JAP`, the exact order needed to claim temporal precedence.

### B. Telling readers *"we did not collect social network data"* on the classrooms from Lu (2022)

In `2024 JAP`'s Limitations section (p. 253), the paper explicitly cites Lu (2022) while claiming that `2024 JAP` lacked ethnic-homophily network data:

> *"Second, while prior research has identified ethnic homophily in social networks as a 'supply-side' mechanism for EAs' Bamboo Ceiling (Lu, 2022), **we did not collect social network data on ethnic homophily and urge future research to do so.**"* [emphasis added]

As the authors' response admits, `2024 JAP, Study 1` uses the same dataset as Lu (2022, *JPSP*) Studies 2–3, which published the ethnic-homophily network data for those classrooms. It is hard to explain how `2024 JAP` could then state that ethnic-homophily network data were not collected. Leaving those existing network records out meant `2024 JAP` never had to test whether perceived creativity still predicted leadership emergence after controlling for Lu (2022)'s competing ethnic-homophily mechanism.

---

## 3. Records Removed, Withheld, or Gated by the Authors

- **Five `.Rhistory` logs containing zero personal identifiers were omitted from Zenodo:** The authors state that `osf.io/gnfwp` was made private because `.Rhistory` files contained participant identifiers, and omitted all `.Rhistory` files from their December 15 Zenodo deposit (`10.5281/zenodo.25250546`). Across all six logs in the OSF ZIP file, only `Study 4/.Rhistory` contains any participant names (two names, with no further participant information); the other five, including the most consequential `Study 6a/.Rhistory`, contain zero personal identifiers.
- **The `.R` script cited to explain Study 6a was withheld as "confidential":** In the text and Footnote 1, the authors state that *"an additional R analysis script provides context for how [the error] likely arose,"* but withhold it from public release because *"this script also contains confidential information."* An `.R` script is plain-text analysis code, not a dataset of student records. Even if a line hardcoded sensitive information, replacing that text with `[REDACTED]` takes minimal effort, making it hard to see why a script so central to their Study 6a defense cannot be shared publicly in redacted form.
- **No position-title records were provided to verify the "data-quality" explanation for `# Better without Spring 2018`:** The authors argue that `# Better without Spring 2018` referred to position-title irregularities (*"Community (1),"* *"Community (2),"* and two Chiefs of Staff) rather than results, yet their December 15 Zenodo file (`Study 5 MBA Leader Election - Including Spring 2018.xlsx`) includes only binary `ClusterLeader` (`0/1`) and omits the position-title column (`ClusterPosition1`) needed to verify those claims. It is also worth noting that in the same `Study 4/.Rhistory` log, when a verifiable data irregularity arose for `Spring 2016`, the authors spelled it out directly (`L77`: `# Spring 2016 is "Who do you view as leaders in your cluster?" (without the 1-5 restriction)`) rather than leaving a terse `# Better without` note. The newly released December 15 Study 5 Excel file also shows that `Spring 2018` was the only one of the 10 semesters where East Asian students (`16.22%`, `6/37`) were elected at a higher rate than White students (`16.16%`, `16/99`). Noting that the pooled difference stays *"virtually unchanged"* does not change the fact that `# Better without Spring 2018` still accurately describes what excluding it did to select results: it widened the White–East Asian gap (`7.27` vs. `6.90` percentage points) and nudged up the authors' own control-adjusted South Asian–East Asian odds ratio (`2.19` vs. `2.16`).
- **The December 15 Zenodo deposit itself sits behind a revocable access token:** The TinyURL in the December 15 response does not point to an open-access Zenodo repository, but to a restricted record accessed via a revocable `?token=` link (`zenodo.org/records/25250546?token=...`), allowing access to be revoked at any time just as `osf.io/gnfwp` was made private.

To follow standard open-data practices, the authors should:

1. **Restore the five identifier-free `.Rhistory` logs** alongside a redacted `Study 4/.Rhistory`.
2. **Post a redacted copy of the Footnote 1 `.R` script** cited to explain Study 6a.
3. **Include the `ClusterPosition1` column** needed to verify the claimed `Spring 2018` title irregularities.
4. **Publish the Zenodo archive under permanent open access** rather than behind a revocable `?token=` link.

---

*Note: On December 15, 2026, Jackson Lu introduced his response on his website by writing: "An anonymous auditor used AI to post a sweeping critique of our Bamboo Ceiling research. Here is our response, with additional analyses and the original data and code..." Yet the new Study 5 spreadsheet uploaded to Zenodo (`Study 5 MBA Leader Election - Including Spring 2018.xlsx`) carries ChatGPT's spreadsheet theme (`name="ChatGPT"` in `xl/theme/theme1.xml`). To avoid asymmetry, we suggest that Lu revise his second sentence to "We used AI to prepare our response..."*
