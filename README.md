# Supplementary Materials Repository

This repository provides supplementary artifacts for the manuscript, including
dataset documentation, analysis notebooks, model implementations, localization
utilities, and firmware used for data acquisition.

## Repository structure

- `dataset/`  
  Anonymized dataset package for review, including `anchors.csv`,
  `example_usage.ipynb`, and detailed schema/collection notes in `dataset/README.md`.

- `supplementary_materials/`  
  Analysis and method artifacts:
  - `dataset_analyze/analyze.ipynb`: dataset exploration.
  - `ranging_system/results.ipynb`: ranging analysis with input logs in
    `ranging_system/data/`.
  - `trajectory_reconstruction/results.ipynb`: trajectory reconstruction analysis
    with accompanying experimental records under `trajectory_reconstruction/experimental_data/`.
  - `models/`: model implementations (`aremnet.py`, `eca_resnet.py`, `deepcir.py`) and comparison notebook (`compare.ipynb`).
  - `kalman/kalman.py`: filtering-based localization pipeline.
  - `utils/`: shared utilities (`uwb_model.py`, `movement_model.py`).

- `twr_firmware/`  
  Embedded firmware and host-side reader for UWB two-way ranging experiments:
  `main.c`, shared data structures, build/flash scripts, and the desktop reader
  in `twr_firmware/reader/`.

## Double-anonymized review note

Submission-identity details are intentionally omitted. The repository is intended
for technical assessment of methods, data processing, and reproducibility artifacts.
