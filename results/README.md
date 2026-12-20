# Results

Files written by the final cell of `cloud-screening-v2.ipynb`:

| File                                                                            | Content                                                                                                        |
| ------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| `manifest.json`                                                               | Configuration, deviations, library versions, CPU, bootstrap group column, split sizes, normalization constants |
| `summary.csv`, `summary_ptq.csv`, `summary_qat.csv`                       | Size, FP32 and int8 F1 under three conventions with 95% bounds, pass flags, minimum Δ                         |
| `decomposition.csv`                                                           | Quantization cost versus size cost, with paired intervals                                                      |
| `method_comparison.csv`, `val_method_comparison.csv`                        | FP32 versus PTQ versus QAT on test and validation                                                              |
| `per_class_iou.csv`                                                           | Per-class IoU, FP32 versus int8                                                                                |
| `rank_by_convention.csv`                                                      | Model ranks under each convention                                                                              |
| `factor_effects.csv`                                                          | Pretraining, distillation, class-weight, resolution and band effects                                           |
| `ptq_ablation.csv`                                                            | Calibration-recipe ablation on validation data                                                                 |
| `qat_check.csv`, `verification.csv`, `verification_qat.csv`               | QAT simulation versus int8, and ONNX versus PyTorch and FP32 versus int8 agreement checks                      |
| `savings_all.csv`, `savings_int8_headline.csv`, `savings_sensitivity.csv` | Byte-weighted savings, tile and codec sensitivity                                                              |
| `h4_conventions.csv`                                                          | Pixel F1 versus savings spread across strict and lenient (hypothesis H4)                                       |
| `prior_table.csv`                                                             | Prior-reweighted savings for the candidate model                                                               |
| `latency.csv`, `activation_memory.csv`                                      | CPU-proxy timing and estimated peak activation memory                                                          |
| `per_run.csv`                                                                 | Every run, precision and recipe                                                                                |
