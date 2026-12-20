# How Small Can an Onboard Cloud Screener Get?

Int8 MobileNet-U-Net cloud masking and downlink savings on Sentinel-2 L1C (CloudSEN12+).

> **Question.** What is the smallest int8-quantized cloud-segmentation model that preserves cloud-mask quality, and how many bytes does discarding cloudy tiles save?

Paper:`10.5281/zenodo.2453627` · Code archive: `10.5281/zenodo.25454161` · Licence: MIT (code), CC0 (data), see `NOTICE.md`

## Summary of findings

We train five MobileNetV2-encoder U-Nets (0.09 to 1.87 M parameters, three seeds each) plus eight single-seed control variants on the expert-labelled CloudSEN12+ L1C patches (bands B02, B03, B04, B08). Models are quantized with post-training static quantization (PTQ) and quantization-aware training (QAT). A model passes if the lower 95% bootstrap bound (over 195 test regions) of its int8 binary F1 is within Δ = 2 percentage points of the FP32 reference.

- **No model smaller than the 2.2 MB reference passes** under any of the three thin-cloud conventions. The reference itself passes only under the strict convention.
- **QAT keeps the int8 penalty near 1 pp** for every model and beats PTQ for all five main models. PTQ is unstable on the small ImageNet-pretrained models.
- **Downlink savings fall much more slowly than F1** as models shrink.
- On one CPU core, int8 gave only 0.88 to 1.21× speed-ups and no full-resolution model met the placeholder real-time requirement.

| Model     | int8 size (KB) | Params (M) | int8 F1, lenient (lower 95% bound) | Min Δ to pass (pp) | Byte-weighted savings at 2% false-drop budget |
| --------- | -------------- | ---------- | ---------------------------------- | ------------------- | --------------------------------------------- |
| ref_w100  | 2214           | 1.87       | 0.901 (0.890)                      | 2.35                | 34.2%                                         |
| w050      | 749            | 0.50       | 0.892 (0.879)                      | 3.53                | 33.3%                                         |
| w050_dep4 | 321            | 0.16       | 0.882 (0.869)                      | 4.52                | 31.9%                                         |
| w035_d16  | 477            | 0.26       | 0.860 (0.847)                      | 6.75                | 28.7%                                         |
| w035_dep4 | 239            | 0.09       | 0.856 (0.841)                      | 7.33                | 27.3%                                         |

Lenient convention, QAT int8, 64 px tiles, zlib codec, τ chosen on validation data; oracle ceiling 40.6%. "KB" means 1024 bytes. All numbers come from `results/paper_exports/`. Savings depend on the assumed in-orbit cloud mix, the codec and the tile size, so read them as a sensitivity analysis and not a forecast (see the paper).

## Repository layout

```
.
├── README.md  LICENSE  NOTICE.md  CITATION.cff  CHANGELOG.md  requirements.txt
├── notebooks/
│   ├── build-cache.ipynb            # builds the cached CloudSEN12+ subset
│   ├── cloud-screening-v1.ipynb     # earlier pipeline
│   └── cloud-screening-v2.ipynb     # final pipeline: train, quantize, evaluate, savings, demo, exports
├── docs/
│   ├── definitions.md               # frozen definitions and the deviations log
│   ├── DATA.md                      # cache contents, how it was built, checksums
│   └── MODELS.md                    # checkpoints and where to get them
├── scripts/
│   ├── check_env.py                 # compares installed versions with the pinned ones
│   └── make_checksums.py            # sha256 for cache and checkpoint files
├── results/
│   ├── paper_exports/               # CSV tables + manifest.json written by the v2 notebook
│   └── figures/                     # figures used in the paper
├── dataset-cache/                   # NOT in git: cached arrays (see docs/DATA.md)
├── models/                          # NOT in git: FP32 and QAT checkpoints (see docs/MODELS.md)
└── working/                         # NOT in git: ONNX files, byte caches, scratch
```

## Setup

Python 3.13 is what the reported runs used.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/check_env.py
```

## Reproducing the results

1. **Build the cache** (needs internet and the `mlstac` loader): run `build-cache.ipynb`, or set `USE_PREBUILT_CACHE` to `False` in `cloud-screening-v2.ipynb` so it builds its own. It keeps expert ("high") labels only: 8,490 train, 535 validation and 975 test patches of 509 px, plus eight 2000 px test scenes.
2. **Set paths.** The notebook reads its configuration from the `CFG` dictionary and from an optional `CFG_OVERRIDE` environment variable (JSON), for example:

   ```bash
   export CFG_OVERRIDE='{"WORKDIR": "./working/", "DATA_DIR": "./dataset-cache"}'
   ```
3. **Run `cloud-screening-v2.ipynb` top to bottom.** With `REUSE_CKPT: true`, finished checkpoints are loaded instead of retrained, so a rerun reproduces the tables without retraining (checkpoints: `docs/MODELS.md`).
4. **Collect outputs.** The last cell writes CSVs and `manifest.json` (config, deviations, library versions, CPU) to `working/paper_exports/`. Copy them to `results/paper_exports/`.

### Dry run on synthetic data

A quick check that the pipeline runs end to end. Metrics from this run are **meaningless** because the models are barely trained.

```bash
export CFG_OVERRIDE='{"USE_SYNTHETIC": true, "USE_PREBUILT_CACHE": false, "WORKDIR": "./work_synth/", "EPOCHS": 2, "MIN_EPOCHS": 1, "PATIENCE": 1, "QAT_EPOCHS": 2, "N_SCENES": 2}'
```

Pretrained weights are downloaded by `timm`, so internet access is required.

## Known limitations

- CloudSEN12+ was assembled to cover a range of cloud conditions and does not represent in-orbit statistics. Data are L1C top-of-atmosphere reflectance, not raw sensor data, and only four bands are used.
- CPU latency comes from one Xeon core (not pinned) and is a relative proxy. The throughput requirement uses placeholder Sentinel-2-like parameters. No claim is made about onboard latency, power or radiation tolerance.
- General-purpose compressors (zlib, LZMA, differencing plus zlib) stand in for an onboard codec; savings are conditional on them.
- The candidate model for the prior table and demo (w050) was chosen post hoc, because no model passed the rule under the headline convention.
- An earlier pipeline version was evaluated on the test set. The final recipe, deployed method and τ were chosen on validation data, but the test results are not a single-shot evaluation.
- Control variants have one seed and mostly use PTQ only. No comparison against non-learned masks or published models is made.

## Citation

See `CITATION.cff`. If you use the dataset, also cite the CloudSEN12 and CloudSEN12+ papers listed in `NOTICE.md`.
