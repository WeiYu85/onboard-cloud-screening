# Data

## Source

CloudSEN12+ (Sentinel-2 L1C), loaded with `mlstac.load("isp-uv-es/CloudSEN12Plus")`. Licence: CC0-1.0 (see `NOTICE.md`).

## What is cached

Only patches with expert (`label_type == "high"`) labels are used. The official train, validation and test split is kept unchanged.

| Split  | Patch size in the source | Patches | Notes                                                                                                    |
| ------ | ------------------------ | ------- | -------------------------------------------------------------------------------------------------------- |
| train  | 509 × 509 px            | 8,490   |                                                                                                          |
| val    | 509 × 509 px            | 535     | the dataset names this split `validation`                                                              |
| test   | 509 × 509 px            | 975     | 195 regions (`roi_id`), used for bootstrapping                                                         |
| scenes | 2000 × 2000 px          | 8       | labelled test patches for the kept-versus-dropped demonstration (random sample, `random_state = SEED`) |

## File format (`dataset-cache/` or `working/`)

For each split name `train`, `val`, `test`, `scenes`:

| File                 | Content                                                                                                                                                                                                  |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `{split}_X.npy`    | uint16, shape `(N, 4, 512, 512)` (scenes: `(8, 4, 2048, 2048)`). Bands in order B02, B03, B04, B08. Digital numbers; reflectance = DN / 10000 with **no offset** (`DN_OFFSET = 0`)           |
| `{split}_Y.npy`    | uint8, shape `(N, 512, 512)` (scenes: `(8, 2048, 2048)`). Values 0 to 3 are the classes; **255 = ignored**                                                                                     |
| `{split}_meta.csv` | Metadata rows of the source patches (test columns include `roi_id`, `equi_id`, `s2_id`, `s2_date`, `thick_percentage`, `thin_percentage`, `cloud_shadow_percentage`, `clear_percentage`) |

Patches are zero-padded to 512 (and 2000 to 2048). Padded pixels are marked 255 where the sum over all 13 bands is zero, and are ignored in every loss and metric (about 1.2% of pixels in the 509 px sets).

Preprocessing at run time: reflectance clipped to [0, 1], standardized with one scalar mean (0.215) and standard deviation (0.169) computed on the training set.

## Size

Roughly 24 GB in total (author's arithmetic: train inputs about 17.8 GB, validation and test inputs about 3.2 GB, labels about 2.7 GB, scenes about 0.3 GB). The files are not committed to git.

## Rebuilding

Run `build-cache.ipynb`, or run `cloud-screening-v2.ipynb` with `USE_PREBUILT_CACHE: false`. Then record checksums:

```bash
python scripts/make_checksums.py dataset-cache --out docs/dataset-checksums.txt
```

## Class statistics (from the notebook)

In a 600-patch training sample the class shares are clear 54.9%, thick cloud 26.4%, thin cloud 10.1% and cloud shadow 8.6%. Mean cloud-plus-shadow fraction per patch is 0.46 (train), 0.48 (validation) and 0.47 (test). This reflects how the benchmark was assembled, not the in-orbit distribution.
