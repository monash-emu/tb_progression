# Development tasks

What the progression paper needs. Mark tasks done (`[x]`) when they are finished and checked (see AGENTS.md). Letters
continue from `tb_acf`'s list, where the cohort stage's tasks are (C, B); references to those are to that list.

## Current focus

1. **Finish the split** (S1-S3).
2. **Settle the progression stage** (D2b), then Reichler (D2c).
3. **Positions on progression** (D6) and how the landscape's uncertainty is carried (D7).
4. **The comparison with Horton et al. and Schwalb et al.** (D8), then their early-disease sources (D5).
5. **Report-quality runs** and the write-up (W1).

## S. After the split from tb_acf

- [ ] **S1. Use the accepted cohort fit.** The landscape is still at hand-copied values (`tb_acf.parameters`,
  `PROGRESSION_STAGE_DEFAULTS`) that predate it. Take them from `load_published("main")` instead, on its grid, and
  record what changes. `test_progression_reference.py` fixes its own values, so it should still pass. The long 6 x 6
  fit will come later under a new tag.
- [ ] **S2. Extrapulmonary disease.** The row's code stays in `tb_acf`; its values and their justification belong here.
  The placeholders were set when pulmonary disease lasted about 0.6 years from entry; in the accepted fit it lasts about
  3, so extrapulmonary disease would no longer be 20% of prevalence. Reset them after S1. `tb_acf` will then make "no
  extrapulmonary row" its default, so ask for the row explicitly here (`grid(..., extrapulmonary=True)`).
- [ ] **S3. Own the progression parameters.** `progression_rate` and `containment_rate` are still read from
  `tb_acf.parameters`, and `Prior` from `tb_acf.cohort_stage.fit`. Define them here before `tb_acf` drops the first two.
- [ ] **S4. Children.** The landscape is adult (4% under 15 in the cohorts that report age). The children's
  curves fit about as well whatever the landscape's drifts, while their untreated TB deaths go from none to nearly all, so a
  good fit does not support the adult landscape for them. Agreed in outline: keep all three age groups in the
  fit; report the children's estimates as conditional on it, with a sensitivity range, and infection to outcome for 15+ only.

## D. Progression from infection to active TB

Method: `docs/progression-stage.md`; structure: `docs/progression-from-infection-structure.md`.

- [ ] **D1. Data.** Collect cohort data on progression after infection: modern contact cohorts
  (Trauer et al. and Sloot et al., the core; Reichler et al. supporting), not historical converter
  cohorts. Reasons: `docs/progression-from-infection-data.md`. Extracted (`tb_acf.latency_data`,
  `01-LatencyCohorts.ipynb`).
- [ ] **D1b. Structure.** General latent structure; everyone enters the highest-risk state; two
  latent states; late route by breakdown (beta), not direct late progression; clearance from
  contained only. This is the structure already in the model.
- [ ] **D2a. Progression stage fit, Trauer and Sloot.** Fit $\pi$ and $\kappa$ (by age), $h$ and
  $\omega$ to the two core studies through the cohort stage's landscape and detection specific to
  contact cohorts, one likelihood per source, with the placeholders as they stand
  (`docs/progression-stage.md` section 9). First version (2026-12-19): `tb_acf.progression_stage.fit`
  (flat priors, NUTS, dense mass matrix) and `tb_acf.natural_history`, run in
  `02-ProgressionStage.ipynb` (4 x 4 grid, 4 x 300 draws, about 40 s). Found: the likelihood has two
  maxima for adults (log-likelihood -511.2 at omega 0.025, a late hazard that decays within about
  two years; -513.8 with slow adult progression and a persistent late hazard, at any omega), and
  omega spreads over most of [0, 1] (adult R-hat 1.14). Children fit both studies closely; adults
  do not: the one adult curve sits between Trauer (2.8% diagnosed by 4.5 years) and Sloot (6.8% by
  2 years), at about 5%. Next: whether the placeholders (D2b; Trauer's censoring and preventive
  therapy especially) explain the adult conflict. Still to add: a command-line runner and saved
  draws, for longer runs.
- [ ] **D2b. Progression stage decisions** (`docs/progression-stage.md` section 8): no offset or an
  offset with baseline screening; preventive therapy (censoring or a protected fraction); Trauer's
  censoring; binomial or beta-binomial; the contact detection rate (one level or one per study).
- [ ] **D2c. Reichler.** Its age mix and selection (TST of 5 mm or more, no preventive treatment)
  represented, then added to the fit. The first maximum-likelihood fit (2026-12-10) showed that
  treating it as adult conflicts with Trauer and Sloot.
- [ ] **D4. Natural history from infection to outcome.** Run the two stages together on a
  cohort of newly infected people: trajectories through every infection state and the
  landscape, under each position on progression that fits the contact cohorts
  (`docs/natural-history-stage.md`, sections 3 and 4).
- [ ] **D5. Horton et al.'s sources on early disease** (Daniels, Madsen, National Tuberculosis
  Institute): read and record them, then check the fitted natural history against them;
  calibrate to them only if that check fails (`docs/natural-history-stage.md`, section 5).
- [ ] **D6. Positions on progression.** Fit with $\omega$ free (flat prior, posterior against
  prior) and at fixed values, 1 (no clearance) and values towards 0 (no late reactivation, the
  limit $h = 0$), each refitted (`docs/progression-stage.md` section 7).
- [ ] **D7. Landscape uncertainty in the progression stage.** Now: the cohort stage's posterior
  means. Options: posterior draws, a summary prior, or a joint fit warm-started from the two
  stages (the reported fit; `docs/natural-history-stage.md` section 6).
- [ ] **D8. Comparison with Horton et al. and Schwalb et al.** Map their states and transitions onto
  this structure and the landscape: which of their positions it contains, which it approximates.

## F. Runs

- [ ] **F1. A runner for longer fits**, with run IDs and saved draws, as `tb_acf`'s `tools/run_cohort_stage.py` and
  `tools/m3/` (its `runs.py` finds folders relative to itself, so it needs its own copy or a change there).
- [ ] **F4. Report-quality runs**: R-hat at most 1.01, enough effective samples.

## G. Code and documentation

- [ ] **G6. Terminology: "latency" becomes "progression" (from infection)**, in code, docs,
  notebooks and parameter descriptions, with the next round of code changes (the `latency`
  branch's `latency_data.py`, `extract_latency_cohorts.py` and `01-LatencyCohorts.ipynb` included).
  "Active" stays: it means macroscopic pathology. In papers, say "infection states" and "TB
  disease", and avoid "latent TB infection" (`docs/progression-from-infection-structure.md`).

## W. Write-up

- [ ] **W1. Figures and text** for the progression paper, with findings written after the runs.
