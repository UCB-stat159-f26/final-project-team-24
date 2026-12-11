# [Title]

[short summary]
This project uses data from the **Berkeley Police Transparency Hub** to examine patterns in reported incidents, police activity, and traffic injury outcomes. The main report (`main.ipynb`) brings together four analyses that explore how these patterns vary by incident type, time, location, and who was involved.

[Binder setup]

---

## Getting Started

### Prerequisites

### Environment Setup

From the repository root, create or update the `proj3` Conda environment using the dependencies in `environment.yml`:

```bash
make env
```

### Running Notebooks

Activate the environment and launch JupyterLab from the repository root:

```bash
conda activate proj3
jupyter lab
```

Open `main.ipynb` for the project report. The `analysis/` directory contains the individual notebooks used to generate the figures and tables. In JupyterLab, open the notebook you want to reproduce and select **Restart Kernel and Run All Cells**.

### Building Files

### MyST Website

## Repository Structure
```bash

```

## Notebooks Overview
| Notebook | Description |
| --- | --- |
| [`analysis/roaduser_analysis.ipynb`](analysis/roaduser_analysis.ipynb) | Compares injury severity in reported 2024 Berkeley crashes by road-user involvement and examines recorded collision factors among crashes involving a car. |

## Key Outputs and Figures
- **Road-user collision severity.** The [severity figure](outputs/images/roaduser_severity.png) compares the serious-or-fatal share across the three road-user groups. The accompanying tables summarize [severity among crashes involving a car](outputs/tables/car_involved_severity.csv), [factors recorded in serious or fatal crashes](outputs/tables/car_involved_severe_factors.csv), and [recorded factors by severity](outputs/tables/car_involved_factors_by_severity.csv).

## Notes
The `data/` directory contains the datasets used by the analysis notebooks. Reusable Python functions are in `functions/`, and their tests are in `tests/`. Generated figures and tables are saved in `outputs/images/` and `outputs/tables/`.

## License