# Anonymized UWB CIR Dataset (Supplementary Material)

A dataset for UWB non-line-of-sight (NLoS) error mitigation and channel condition classification. Collected using SynchronicIT SFM10-DEV boards based on the NXP Trimension OL23D0 chipset. Includes estimated and ground-truth distances, LoS/NLoS labels, and Channel Impulse Response (CIR) data.

## Contents

- `data.pkl`: Main dataset in `pandas` DataFrame format.
- `anchors.csv`: Anchor positions (x, y in cm).
- `example_usage.ipynb`: Code to explore, visualize, and prepare data for machine learning models.
- `setup.pdf`: Schematic of the experimental setup.

## Dataset Description

Each sample in the dataset contains:

| Column  | Description                     |
|---------|---------------------------------|
| `a`     | Anchor ID (hex string)          |
| `x`,`y` | Tag position (cm)               |
| `gt`    | Ground-truth distance (cm)      |
| `D`     | Measured distance (cm)          |
| `e`     | Measurement error (D - gt) (cm) |
| `l`     | LoS label (1 = LoS, 0 = NLoS)   |
| `CIR`   | 136 complex-valued CIR samples  |

## Data Collection Setup

### Environment
- Indoor classroom of approximately 6 m x 8 m
- Four fixed UWB anchors mounted in room corners
- A mobile UWB tag moved across a predefined grid within one quadrant
- Devices mounted vertically at a height of 120 cm
- NLoS conditions introduced by human occluders

A schematic of the experimental setup, including anchor positions, the tag movement grid, and room layout, is provided in `setup.pdf`.

### Equipment
- SynchronicIT SFM10-DEV development boards (SFM10-MOD module) with NXP Trimension OL23D0 UWB chipset. [Official website](https://www.synchronicit.nl/hardware?topic=SFM10-DEV)
- Custom firmware implementing Double-sided Two-Way Ranging (DS-TWR). [Source code link is omitted for double-blind review.]()
  
### Radio Configuration
- IEEE 802.15.4z (HRP UWB)
- UWB channel 5 (center frequency: 6489.6 MHz, bandwidth: 499.2 MHz)
- SHR preamble length: 32 symbols

### Measurement Protocol
- DS-TWR using Final message for CIR acquisition
- Approximate sampling rate: 270 Hz
- 136 complex CIR samples per record:
  - 8 samples prior to the first path
  - 128 samples starting from and following the first path

### LoS/NLoS Labeling

To enable supervised learning and error analysis under varied conditions, each measurement was automatically labeled as LoS or NLoS using an optical line-of-sight tracking system.

## Getting Started

See `example_usage.ipynb` for a demonstration of how to:
- Load and inspect the dataset
- Prepare the data for training using PyTorch

## Licensing

Licensed under Creative Commons Attribution 4.0 International (CC BY 4.0) license.

## Acknowledgments

Omitted for double-blind review.

## Citation & Contact

Omitted for double-blind review.
