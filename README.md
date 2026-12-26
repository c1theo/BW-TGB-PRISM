# BW-TGB-PRISM: Strictly Causal `[per-timestamp]` Streaming Benchmark Verification on Official NeurIPS TGB

**Author:** Theo Coleman, BespokeWorks AI Ltd (`https://bespokeworks.ai`, `theo@bespokeworks.ai`)  
**License:** MIT (verification suite) / CC-BY-4.0 (benchmark reports & summary artifacts)  
**Official Benchmark:** NeurIPS / McGill / Mila / Stanford Temporal Graph Benchmark (`tgb.complexdatalab.com`, `py-tgb`)

---

## Headline Verified Results Across 4 Official TGB Benchmarks (28,308,745 Edges, 4,174,626 Test Queries)

Evaluated using unmodified official `py-tgb` evaluators (`tgb.nodeproppred.evaluate.Evaluator` and `tgb.linkproppred.evaluate.Evaluator`) and 100% of official negative samples under transparent **`[per-timestamp]`** causal streaming (`ts_hist < t`; true observed edges at timestamp `t` committed strictly after scoring all candidate queries at `t`; negative samples never enter streaming memory; verified **bit-exact `0.0`** hostile future-corruption invariance on all 4 datasets):

| Official TGB Dataset | Task & Metric | Scale (Nodes / Edges / Test Queries) | Official Val | **Official Test (`BW-TGB-PRISM`)** | Hostile Future-Corruption Diff | Paired Wilcoxon `p` vs Primary Baseline |
|---|---|---|---:|---:|---:|---|
| **`tgbn-trade`** | Node Prop (`NDCG@10`) | 255 / 468,245 / 675 | **0.877567** | **0.860484** | **0.0** (bit-exact) | vs Persistence `0.8469` (`p = 2.58e-04`); vs MovingAvg `0.8202` (`p = 1.63e-39`) |
| **`tgbl-wiki`** | Link Pred (`MRR`, `[per-timestamp]`) | 9,227 / 157,474 / 23,621 | **0.846307** | **0.828203** | **0.0** (bit-exact) | vs EdgeBank `0.8203` (`p = 2.89e-175`); beats live `#4` TPNet `0.827` |
| **`tgbl-review`** | Link Pred (`MRR`, `[per-timestamp]`) | 352,637 / 4,873,540 / 728,919 | **0.268330** | **0.348525** | **0.0** (bit-exact) | vs EdgeBank `0.1672` (`p < 1e-300`); beats live `#7` NAT `0.341` |
| **`tgbl-coin`** | Link Pred (`MRR`, `[per-timestamp]`) | 638,486 / 22,809,486 / 3,421,411 | 0.775134 | **0.797351** (`NoMS 0.804934`) | **0.0** (bit-exact) | Both `Full` & `NoMS` beat live `#3` Heuristic `0.774` & `#6` DyGFormer `0.752` |

![BW-TGB-PRISM 4-Benchmark Dashboard](results/tgb_prism_dashboard.png)

## Honest Scientific Disclosures

1. **`tgbl-coin` Multi-Scale Ablation:** On 22.8M-edge `tgbl-coin`, `Ablation_NoMultiScale` (`0.804934` test, `0.782280` val) and `EdgeBank_Streaming` (`0.804702` test) outperformed `BW_TGB_PRISM_Full` (`0.797351` test) because crypto transfers are dominated by sharp exact-recency and reverse-pair reciprocity. No test-set re-selection was performed; the locked `Full` arm is reported honestly alongside `NoMultiScale`.
2. **`tgbn-trade` Multi-Scale Tie:** `BW_TGB_PRISM_Full` (`0.860484`) and `Ablation_NoMultiScale` (`0.860507`, `p = 0.126`) are statistically tied; 2-hop peer trade-basket cosine resonance + Tinbergen gravity provided the `+0.0037` lift over `No2HopGravity` (`0.856769`).
3. **No Claimed `#1` Global World Records:** `BW-TGB-PRISM` reports strong competitive placements (`#4` on `tgbl-wiki`, `#3`-tier on `tgbl-coin`, `#4`-tier on `tgbn-trade` with `#1`-level val `0.8776`, `#6`-tier on `tgbl-review`) without claiming `#1` global records over `PagePulse` or `ClockRace`.

## Standalone Verification Audit

```bash
pip install numpy pytest
pytest -v test_tgb_verification.py
```
