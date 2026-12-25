# Notice: data, models and third-party material

## Code

The code in this repository is released under the MIT licence (see `LICENSE`).

## Dataset: CloudSEN12+

- Licence: **CC0-1.0** (public-domain dedication), as stated on the dataset card. The older CC BY-NC release of CloudSEN12 is **not** used.
- Please cite the dataset papers:
  - Aybar, C., et al. (2022). CloudSEN12, a global dataset for semantic understanding of cloud and cloud shadow in Sentinel-2. *Scientific Data*, 9, 782. https://doi.org/10.1038/s41597-022-01878-2
  - Aybar, C., et al. (2024). CloudSEN12+: The largest dataset of expert-labeled pixels for cloud and cloud shadow detection in Sentinel-2. *Data in Brief*, 56, 110852. https://doi.org/10.1016/j.dib.2024.110852
- The cached arrays in `dataset-cache/` are a derived subset (four bands, expert labels, 509 px patches zero-padded to 512, plus eight 2000 px scenes padded to 2048). The arrays are not committed to this repository; only the small `*_meta.csv` metadata files are. `docs/DATA.md` explains how to rebuild the arrays.

## Sentinel-2 / Copernicus

CloudSEN12+ is built from Copernicus Sentinel-2 L1C data. Copernicus Sentinel data are free to use, and the acknowledgement required by the Copernicus service must be given.

- Acknowledgement text: **Contains modified Copernicus Sentinel data 2018-2022.**
- No freshly downloaded Sentinel-2 granules are used in the reported experiments.

## Pretrained weights

### Encoder initialisation

Encoders are initialised from ImageNet-pretrained MobileNetV2 weights distributed through `timm` where a checkpoint exists (width 1.0 and 0.5). No pretrained 0.35-width checkpoint exists, so those models start from scratch.

### External baseline models (comparison only, not redistributed)

- The pretrained networks `UNetMobV2_V2` and `dtacs4bands` come from the `cloudsen12_models` package (ISP group, University of Valencia) and are released under **CC BY-NC 4.0** (non-commercial). They are downloaded at run time from https://huggingface.co/isp-uv-es/cloudsen12_models and are **not** stored in this repository. Do not use them commercially.
- The `cloudsen12_models` Python package itself is installed from PyPI (version 1.0.2) and is published under its own licence (LGPL-3.0, as stated on the model card).
- The decision-tree baseline is trained by `notebooks/baseline-cloudsen12.ipynb` on the CC0 CloudSEN12+ training split and is not distributed.

## Third-party software

PyTorch, torchvision, timm, ONNX, ONNX Runtime, mlstac, NumPy, pandas, matplotlib, scikit-learn, tqdm, requests, rasterio, cloudsen12_models and georeader-spaceml are used under their own licences; see each project.

## Scope statement

This work is a research study. Cloud-screening results are **not** a certified onboard solution. CPU timings are a relative proxy only and make no claim about onboard latency, power, energy, thermal behaviour or radiation toleranc

# Notice: data, models and third-party material

## Code

The code in this repository is released under the MIT licence (see `LICENSE`).

## Dataset: CloudSEN12+

- Licence: **CC0-1.0** (public-domain dedication), as stated on the dataset card. The older CC BY-NC release of CloudSEN12 is **not** used.
- Please cite the dataset papers:
  - Aybar, C., et al. (2022). CloudSEN12, a global dataset for semantic understanding of cloud and cloud shadow in Sentinel-2. *Scientific Data*, 9, 782. https://doi.org/10.1038/s41597-022-01878-2
  - Aybar, C., et al. (2024). CloudSEN12+: The largest dataset of expert-labeled pixels for cloud and cloud shadow detection in Sentinel-2. *Data in Brief*, 56, 110852. https://doi.org/10.1016/j.dib.2024.110852
- The cached arrays in `dataset-cache/` are a derived subset (four bands, expert labels, 509 px patches zero-padded to 512, plus eight 2000 px scenes padded to 2048). They are not committed to this repository; `docs/DATA.md` explains how to rebuild them.

## Sentinel-2 / Copernicus

CloudSEN12+ is built from Copernicus Sentinel-2 L1C data. Copernicus Sentinel data are free to use, and the acknowledgement required by the Copernicus service must be given.

- Acknowledgement text: **Contains modified Copernicus Sentinel data 2018-2022.**
- No freshly downloaded Sentinel-2 granules are used in the reported experiments.

## Pretrained weights

Encoders are initialised from ImageNet-pretrained MobileNetV2 weights distributed through `timm` where a checkpoint exists (width 1.0 and 0.5). No pretrained 0.35-width checkpoint exists, so those models start from scratch.

## Third-party software

PyTorch, torchvision, timm, ONNX, ONNX Runtime, mlstac, NumPy, pandas, matplotlib, scikit-learn, tqdm, requests and rasterio are used under their own licences; see each project.

## Scope statement

This work is a research study. Cloud-screening results are **not** a certified onboard solution. CPU timings are a relative proxy only and make no claim about onboard latency, power, energy, thermal behaviour or radiation tolerance.
