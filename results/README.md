# Results

## `paper_exports/`

Files written by the final cells of `cloud-screening-v2.ipynb`:

| File                                                                            | Content                                                                                                                                                                                  |
| ------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `manifest.json`                                                               | Configuration, deviations, library versions, CPU, bootstrap group column, split sizes, normalization constants                                                                           |
| `summary.csv`, `summary_ptq.csv`, `summary_qat.csv`                       | Size, FP32 and int8 F1 under three conventions with 95% bounds, pass flags, minimum Δ                                                                                                   |
| `decomposition.csv`                                                           | Quantization cost versus size cost, with paired intervals                                                                                                                                |
| `method_comparison.csv`, `val_method_comparison.csv`                        | FP32 versus PTQ versus QAT on test and validation                                                                                                                                        |
| `per_class_iou.csv`                                                           | Per-class IoU, FP32 versus int8                                                                                                                                                          |
| `rank_by_convention.csv`                                                      | Model ranks under each convention                                                                                                                                                        |
| `factor_effects.csv`                                                          | Pretraining, distillation, class-weight, resolution and band effects                                                                                                                     |
| `ptq_ablation.csv`                                                            | Calibration-recipe ablation on validation data                                                                                                                                           |
| `qat_check.csv`, `verification.csv`, `verification_qat.csv`               | QAT simulation versus int8, and ONNX versus PyTorch and FP32 versus int8 agreement checks                                                                                                |
| `savings_all.csv`, `savings_int8_headline.csv`, `savings_sensitivity.csv` | Byte-weighted savings, tile and codec sensitivity                                                                                                                                        |
| `h4_conventions.csv`                                                          | Pixel F1 versus savings spread across strict and lenient (hypothesis H4)                                                                                                                 |
| `prior_table.csv`                                                             | Prior-reweighted savings for the candidate model                                                                                                                                         |
| `latency.csv`, `activation_memory.csv`                                      | CPU-proxy timing and estimated peak activation memory                                                                                                                                    |
| `per_run.csv`                                                                 | Every run, precision and recipe                                                                                                                                                          |
| `v2_counts.npz`                                                               | Per-patch test counts (tp, fp, fn, tn; shape 975 × 4) of the five main models, three seeds, int8 (QAT) and FP32, three conventions. Keys: `{model}_{int8\|fp32}__{seed}__{convention}` |

## `baseline/`

Written by `notebooks/baseline-cloudsen12.ipynb` (external anchors, paper Section 5.9):

| File                      | Content                                                                                                                                                |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `baseline_results.json` | Per-model F1 (three conventions, 95% intervals), per-class IoU, savings, parameters, class mapping, weight SHA-256, software versions, comparison rows |
| `baseline_table.csv`    | One row per baseline: F1, IoU, savings, parameters                                                                                                     |
| `comparison_table.csv`  | Our five int8 models and the baselines side by side: F1 with intervals, minimum Δ, size, savings                                                      |
| `paired_vs_ours.csv`    | Paired F1 differences (baseline minus our model) with 95% intervals, all conventions                                                                   |
| `counts_{model}.npz`    | Per-patch test counts of each baseline (975 × 4 per convention)                                                                                       |

## `figures/`

| File                                                                     | Content                                                       |
| ------------------------------------------------------------------------ | ------------------------------------------------------------- |
| `fig1_pareto_size_vs_f1.png`                                           | Paper Figure 1: int8 F1 against model size, three conventions |
| `fig2_kept_vs_dropped_scene0.png`, `fig2_kept_vs_dropped_scene1.png` | Paper Figure 2: kept-versus-dropped demonstration             |
| `fig3_baseline_comparison.png`                                         | Paper Figure 3: our models against the released networks      |
| `fig_savings_vs_falsedrop_and_priors.png`                              | Savings against false-drop rate and prior-reweighted savings  |
