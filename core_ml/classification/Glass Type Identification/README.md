# Glass Type Identification

A machine learning classification project that predicts the **type of glass** from its physical and chemical properties. This mini-project walks through a complete ML workflow: data understanding, exploratory data analysis (EDA), outlier detection, preprocessing, and (planned) model training and evaluation.

## Project Overview

Glass is classified into several types based on the concentration of its constituent oxides. Given a set of measurable features — refractive index and the content of sodium, magnesium, aluminum, silicon, potassium, calcium, barium, and iron — the goal is to build a classifier that reliably identifies the glass type. This is a classic **multi-class classification** task with real-world relevance to forensic science, where glass fragments found at a crime scene must be matched to their source type.

## Dataset

The dataset contains `214` samples (cleaned to `210`), each described by `9` numeric features and one target column `Type`.

**Features:**
| Feature | Description |
| --- | --- |
| `RI` | Refractive index |
| `Na` | Sodium (Na₂O) weight percent |
| `Mg` | Magnesium (MgO) weight percent |
| `Al` | Aluminum (Al₂O₃) weight percent |
| `Si` | Silicon (SiO₂) weight percent |
| `K` | Potassium (K₂O) weight percent |
| `Ca` | Calcium (CaO) weight percent |
| `Ba` | Barium (BaO) weight percent |
| `Fe` | Iron (Fe₂O₃) weight percent |

**Target — glass `Type` (multi-class, imbalanced):**
| Type | Description | Share |
| --- | --- | --- |
| `1` | building windows (float processed) | ~33% |
| `2` | building windows (non-float processed) | ~36% |
| `3` | vehicle windows (float processed) | ~8% |
| `5` | containers | ~6% |
| `6` | tableware | ~4% |
| `7` | headlamps | ~14% |

*(Note: type `4` is absent from this dataset.)*

## Project Structure

```text
Glass Type Identification/
├── .vscode/
│   └── settings.json              # Editor settings
├── data/
│   ├── glass.csv                  # Raw dataset
│   └── glass_clean.csv            # Cleaned dataset
├── notebooks/
│   ├── data_understanding.ipynb   # Initial data exploration
│   └── eda.ipynb                  # Exploratory data analysis
├── src/
│   └── visualization.py           # Visualization utilities
├── utils/
│   └── eda.py                     # EDA helper functions (outliers)
├── README.md                      # This file
├── requirements.txt               # Project dependencies
└── test.ipynb                     # Test notebook
```

### Directory Descriptions

| Directory / File | Description |
| --- | --- |
| `data/` | Raw (`glass.csv`) and cleaned (`glass_clean.csv`) datasets |
| `notebooks/` | Jupyter notebooks for data understanding and EDA |
| `src/` | Core source code, including visualization helpers (`plot_feature_distribution`) |
| `utils/` | Reusable utilities, e.g. `suspicious_values` and `get_most_suspicious_values` for outlier detection (z-score / IQR) |
| `test.ipynb` | Notebook used for testing/experimentation |

## Setup

### Prerequisites
- Python 3.9+
- Jupyter Notebook or VS Code with Python support

### Installation
1. Clone the repository and navigate to the project folder:
   ```bash
   git clone https://github.com/Erfan-Taherirani/Applied-ML-Lab.git
   cd "Applied-ML-Lab/core_ml/classification/Glass Type Identification"
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Open a notebook:
   ```bash
   jupyter notebook
   ```

## Workflow Status

- [x] Set up project structure
- [x] Data understanding (`notebooks/data_understanding.ipynb`)
- [x] Exploratory data analysis & outlier detection (`notebooks/eda.ipynb`)
- [ ] Model training and evaluation (planned)
- [ ] Results and interpretation (planned)

🚧 This project is a work in progress; structure and content are subject to change as development continues.

## Contact

For questions, collaborations, or feedback, please contact the maintainer.

- Email: e.taherirani81@gmail.com
- GitHub: [Erfan-Taherirani](https://github.com/Erfan-Taherirani)
