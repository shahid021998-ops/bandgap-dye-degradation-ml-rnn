# Machine Learning for Band Gap Analysis and Dye Degradation Forecasting

[![DOI](https://img.shields.io/badge/DOI-10.26434%2Fchemrxiv.15015219%2Fv1-blue)](https://doi.org/10.26434/chemrxiv.15015219/v1)
[![Python](https://img.shields.io/badge/Python-Machine%20Learning-green)](https://www.python.org/)
[![ORCID](https://img.shields.io/badge/ORCID-Shahid%20Ali-brightgreen)](https://orcid.org/0009-0008-6807-9356)

## Research Overview

This study investigates the relationship between semiconductor band gap and methylene blue degradation using machine learning and recurrent neural networks. It combines published research data with experimental measurements to evaluate photocatalytic performance and forecast dye degradation.

## Research Objectives

- Predict methylene blue degradation from band gap and experimental conditions.
- Investigate the prediction of band gap from dye degradation.
- Evaluate the reliability of machine learning models across independent studies.
- Forecast dye degradation using early experimental measurements.

## Dataset

- 257 published measurements
- 85 independent research studies
- 6 experimentally investigated materials

### Experimental Materials

- Graphene oxide (GO)
- Reduced graphene oxide (rGO)
- Cobalt–iron oxide (CFO)
- CFO/GO
- CFO/rGO (Sequential synthesis)
- CFO/rGO (One-pot synthesis)

## Machine Learning Models

- Linear Regression
- Ridge Regression
- Random Forest
- XGBoost
- Feedforward Neural Network (FNN)
- Gated Recurrent Unit (GRU)-based RNN

## Key Findings

| Parameter | Result |
|---|---|
| Published measurements | 257 |
| Independent studies | 85 |
| Experimental materials | 6 |
| Best cross-study rate constant R² | 0.07 |
| Best cross-study band gap R² | 0.00 |
| RNN average R² | 0.84 |
| RNN mean absolute error | Approximately 5 percentage points |
| Initial experimental data required for forecasting | 30 minutes |

- Band gap alone was insufficient to reliably predict dye degradation across different experimental conditions.
- Lower band gaps were associated with faster degradation in 71% of 45 individual studies.
- Early reaction kinetics provided useful information for forecasting subsequent dye degradation.
- The GRU-based RNN demonstrated potential for rapid photocatalyst screening.

## Research Applications

- Computational chemistry
- Photocatalyst screening
- Machine learning for materials science
- Environmental remediation
- Materials property prediction
- Reaction kinetics forecasting

## Research Paper

**Experimental and AI-Driven Investigation of Band Gap and Methylene Blue Degradation Using Machine Learning and Recurrent Neural Networks**

Shahid Ali and Muhammad Akhyar Farrukh (2026).

ChemRxiv Preprint

**DOI:** https://doi.org/10.26434/chemrxiv.15015219/v1

## Researcher

**Shahid Ali**

MPhil Chemistry  
University of Central Punjab, Lahore, Pakistan

- Research interests: Nanomaterials, Computational Chemistry, Machine Learning and Photocatalysis
- ORCID: https://orcid.org/0009-0008-6807-9356
- GitHub: https://github.com/shahid021998-ops
- Email: shahid021998@gmail.com
