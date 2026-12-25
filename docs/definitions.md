
# Frozen definitions and deviations log

This file fixes the definitions used in the paper and lists every place where the work departs from the plan. Section numbers refer to the paper.

## 1. Data and labels

- Source: CloudSEN12+ Sentinel-2 L1C (CC0), expert ("high") labels only, official split: 8,490 train, 535 validation and 975 test patches of 509 px (195 test regions, column `roi_id`), plus eight 2000 px test scenes for the demonstration.
- Bands B02, B03, B04, B08. Reflectance = DN / 10,000 with no offset, clipped to [0, 1], standardized with one scalar mean (0.215) and standard deviation (0.169) from the training set.
- Patches are zero-padded to 512 × 512 (scenes: 2000 to 2048). Pixels whose 13 bands all sum to zero are marked 255 and ignored in every loss and metric (about 1.2% of pixels).
- Classes: 0 clear, 1 thick cloud, 2 thin cloud, 3 cloud shadow; 255 ignored.

## 2. Binary task and thin-cloud conventions

The positive class is the **unusable pixel**. F1 is computed from pooled confusion counts.

| Convention         | Unusable (positive) | Scored pixels             |
| ------------------ | ------------------- | ------------------------- |
| strict             | thick, thin, shadow | all labelled pixels       |
| lenient (headline) | thick, shadow       | all labelled pixels       |
| thin_excluded      | thick, shadow       | thin-cloud pixels removed |

## 3. Reference, tolerance rule and minimum tolerance

- Reference: `ref_w100` (the largest FP32 model). Reference F1 is the seed-averaged FP32 F1: 0.925 (strict), 0.914 (lenient), 0.931 (thin_excluded).
- A model passes at tolerance Δ under a convention if the lower 95% bound of its int8 F1 is at least the reference F1 minus Δ. The conventional tolerance is Δ = 2 pp.
- Minimum Δ = reference F1 minus the lower bound. A negative value means the lower bound is above the reference.
- Intervals are 95% percentile intervals from 1,000 bootstrap resamples of test regions (seed 0; validation uses seed 1). All models share the resamples, so differences are paired.
- Main models use seeds 42, 43 and 44; control and extra variants use seed 42 only.
- "Size" is the int8 file size in bytes divided by 1024 ("KB"). Parameters, MACs at 512² and estimated peak activation memory are also reported.

## 4. Models and training

- U-Net with a MobileNetV2 encoder (timm) and a depthwise-separable decoder; see `docs/MODELS.md` for the specifications.
- Loss: class-weighted cross-entropy (weights proportional to the inverse square root of class frequency) plus Dice, padding ignored.
- AdamW, learning rate 2e-4, weight decay 1e-4, two warm-up epochs, cosine decay over up to 100 epochs, batch size 16, random 256 × 256 crops.
- Augmentation: horizontal and vertical flips (p = 0.5 each), rotation by a random multiple of 90°, multiplicative reflectance jitter U(0.9, 1.1).
- Checkpoint selection: best validation mIoU on at most 300 validation patches; early stopping with patience 15 after at least 50 epochs.
- Distillation (all students except the reference): 0.5 × supervised loss + 0.5 × temperature-scaled (T = 2) KL divergence to a frozen same-seed reference.

## 5. Quantization

- ONNX Runtime static quantization, QDQ format, per-channel int8 weights, uint8 activations. Calibration: 300 training patches stratified by cloud fraction.
- PTQ recipe chosen on validation data: percentile calibration with uint8 activations (`pct_u8`).
- QAT: batch-norm folded, fake quantization, at most 15 epochs, learning rate 2e-5 (cosine), self-distillation from the model's FP32 start, observers frozen after three epochs, best epoch by fake-quantized validation mIoU (epoch 0 is a candidate).
- Deployed method for all downstream analyses: QAT (mean validation F1 2.4 pp above PTQ).
- Every deployed graph is checked to contain no float convolutions.

## 6. Tile policy and byte-weighted savings

- 64 × 64 px tiles; tiles with fewer than half their pixels labelled are ignored.
- Under the lenient convention, a tile has predicted valid fraction v̂ and true valid fraction v. It is dropped if v̂ < τ and is worthwhile if v ≥ u = 0.5.
- b = compressed tile size (four bands as uint16, channels first, zlib level 6).
- Savings S(τ) = bytes of dropped tiles / bytes of all tiles. False-drop rate FDR(τ) = worthwhile tiles dropped / worthwhile tiles. Oracle savings = bytes of tiles with v < u / all bytes.
- τ is the largest value on the grid {0.01, 0.02, 0.03, 0.04, 0.05, 0.075, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9} whose validation FDR is at most 2%. It is applied unchanged to the test set, so the test FDR may exceed the budget and is reported as measured. If no τ qualifies the run is infeasible.
- Prior reweighting: S(π) = (π·d_C + (1 − π)·d_U) / (π·b_C + (1 − π)·b_U) with group means of dropped and total bytes per tile in the cloud-dominated (v < u) and usable groups.
- The tile mask (about one bit per tile) is neglected.

## 7. Latency, throughput and memory

- ONNX Runtime 1.32.0, one thread of an Intel Xeon CPU at 2.0 GHz, batch size 1, 20 warm-up and 200 timed runs, median and 95th percentile, core not pinned.
- Required pixel rate R = (W/g)(v/g) with swath W = 290 km, ground sample distance g = 10 m and ground speed v = 6.6 km/s: 19.1 Mpx/s. Capacity = (blk·ds)² / latency; margin = capacity / R.
- Peak activation memory from graph liveness with int8 activations, weights excluded, no in-place reuse.

## 8. External baselines (added in v1.1.0)

- Same 975 test patches, 535 validation patches, padded canvases, three conventions, bootstrap resamples and tile policy as the main models.
- `UNetMobV2_V2` (all 13 bands) and `dtacs4bands` (B08, B04, B03, B02) are used as released (cloudsen12_models 1.0.2), at FP32, on DN / 10,000, with no fine-tuning, calibration or standardization on our data.
- The class order of each model's output is checked on validation by testing all 24 relabelings; the result is the identity for both models.
- τ for the baselines is chosen on validation with the same grid and budget.
- Decision tree: depth 6, minimum 500 samples per leaf; features B02, B03, B04, B08, (B08 − B04) / (B08 + B04) and the mean of the four bands; 300 random training patches × up to 4,000 labelled pixels; seed 0.
- Paired differences are baseline minus our model on shared bootstrap resamples. Per-patch counts: `results/paper_exports/v2_counts.npz` (main models) and `results/baseline/counts_*.npz` (baselines).
- Baseline sizes are FP32 file sizes in KB (1,024 bytes).

## 9. Deviations log

1. Percentile and entropy PTQ recipes were calibrated on about 50 images (every sixth of the 300 stratified patches) instead of 300, because of RAM limits.
2. Signed-activation recipes left 20 convolutions in float on the runtime used and were excluded.
3. The candidate model for the prior table and the demonstration (`w050`) was chosen post hoc as the smallest model within twice the tolerance, because no model passed under the headline convention.
4. An earlier pipeline version was evaluated on the test set; the PTQ recipe selection, QAT and selecting τ on validation data were motivated by those results. The recipe, deployed method and τ were chosen on validation data, but the test results are not a single-shot evaluation.
5. Initialization is confounded with width at 0.35 (no pretrained 0.35-width checkpoint exists), and decoder width was not varied independently of encoder width.
6. Control and extra variants use one seed and PTQ only.
7. Under the strict convention the 2% false-drop budget was reachable for only some seeds.
8. Rounding corrections in paper Table 2 for v1.1.0 (values rounded twice): reference thin-excluded F1 0.918 → 0.917 (exact value 0.917499…) and `w035_d16` lenient lower bound 0.847 → 0.846. No result changed.
9. Int8 re-quantization is not bit-reproducible across environments. A local re-run (Windows, Python 3.11, torch 2.12.1) reloaded the same checkpoints (FP32 results identical) but its int8 results differed slightly (for example `w035_d16` lower bound 0.8425 versus 0.8465, `w050` savings 32.4% versus 33.3%). The paper and `v2_counts.npz` use the Kaggle run.
10. The external baselines were run on a different machine from the main models (versions in `results/baseline/baseline_results.json`). Only parameters and file sizes are reported for them; no latency is reported.
