# Band gap, dye removal and forecasting with a GRU

**Shahid Ali · Photocatalysis and machine learning**

Can a semiconductor’s band gap tell us how quickly it will remove methylene blue from water? Within 71% of 45 studies that allowed a comparison, a lower band gap accompanied a higher rate constant. Across independent studies, the relationship was too weak to guide material selection on its own.

This repository presents the reported results and the code used to plot them. It covers two prediction tasks with different inputs and validation designs.

![Model scores across held-out studies and a separate summary of the GRU forecast](figures/results.svg)

## 1. Can a model generalize to another study?

The analysis used **257 measurements from 85 studies**. All observations from a study stayed together during five-fold cross-validation, repeated five times. Ridge, random forest and XGBoost used grouped inner folds for tuning.

| Target | Highest mean R² among fitted models | Model | Mean absolute error for that model |
|---|---:|---|---:|
| log₁₀(k) | 0.07 | XGBoost | 0.320 log units |
| Final dye removal | −0.05 | Random forest | 20.7 percentage points |
| Band gap | 0.00 | Ridge | 0.418 eV |

The training-mean baseline reached −0.02 for final removal, ahead of all five fitted models. The plot shows one standard deviation across repetitions. The small differences between models should be interpreted in light of this variation.

## 2. Can early measurements predict the rest of a run?

A recurrent neural network with 12 gated recurrent units (GRU) used readings at **10, 20 and 30 minutes** to forecast later readings from the same run. The material being evaluated was excluded from training.

Across 20 training runs, mean R² was **0.84** and mean absolute error was **4.9 percentage points** (range 4.3–5.4). Only six materials were tested. The advantage over random forest and the first-order kinetic model was inconclusive. The GRU had access to early experimental measurements, so its score cannot be compared directly with the cross-study scores.

## Data availability

**The data supporting this study are available from Shahid Ali upon reasonable request.** To request the CSV files, please [open a GitHub issue](https://github.com/shahid021998-ops/bandgap-dye-degradation-ml-rnn/issues/new) specifying which data you need. Please keep private contact details out of public issues.

After receiving the files, create a local `data/` folder next to `analyze.py` and place `materials.csv`, `cross_study.csv` and `forecast_summary.csv` inside it. The figure above can be viewed without these files.

## Rebuild the figure

With Python 3.12 in a virtual environment, run these commands from the repository root.

```bash
python -m pip install -r requirements.txt
python analyze.py
```

The script checks the CSV summaries, identifies the highest mean R² among fitted models for each target and writes [results.svg](figures/results.svg). Tested with pandas 2.2.3 and Matplotlib 3.10.8.

| File | Contents and source |
|---|---|
| `materials.csv` | Table 1. Optical energy (eV), final removal (%), apparent rate constant (min⁻¹) and run duration (min) for six materials. |
| `cross_study.csv` | Table 2. Mean R², SD of R² and mean absolute error for each target, including the training-mean baseline. FNN denotes the feedforward neural network. |
| `forecast_summary.csv` | Reported GRU performance across repeated training runs. The suffix pp means percentage points. |

GO denotes graphene oxide, rGO reduced graphene oxide and CFO cobalt–iron oxide. D and OP refer to sequential deposition and one-pot synthesis. See the [companion experimental project](https://github.com/shahid021998-ops/green-synthesis-cfo-rgo-environmental-applications) for the preparation comparison.

**Reproducibility limits.** These tables summarize the manuscript. The script does not retrain the models. Repeating the original analysis requires the processed literature records, study assignments, experimental time series, preprocessing and training code. The six endpoint measurements alone cannot reconstruct the curves.

## Research and attribution

- Shahid Ali and Muhammad Akhyar Farrukh (2026). [ChemRxiv preprint, version 1](https://doi.org/10.26434/chemrxiv.15015219/v1).
- Ali et al. [Source literature dataset on Zenodo](https://doi.org/10.5281/zenodo.13843658), CC BY 4.0.
- [Shahid Ali on ORCID](https://orcid.org/0009-0008-6807-9356) · [GitHub profile](https://github.com/shahid021998-ops)
