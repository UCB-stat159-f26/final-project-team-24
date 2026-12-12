# Public Safety in Berkeley

This project uses data from the **Berkeley Police Transparency Hub** to examine patterns in reported incidents, police activity, and traffic injury outcomes. The main report (`main.ipynb`) brings together four analyses that explore how these patterns vary by incident type, time, location, and who was involved.

[Binder setup]

---

## Getting Started

### Prerequisites

### Environment Setup

From the repository root, create or update the `proj3-environment` Conda environment using the dependencies in `environment.yml`:

```bash
make env
```

### Running Notebooks

Activate the environment and launch JupyterLab from the repository root:

```bash
conda activate proj3-environment
jupyter lab
```

Open `main.ipynb` for the project report. The `analysis/` directory contains the individual notebooks used to generate the figures and tables. In JupyterLab, open the notebook you want to reproduce and select **Restart Kernel and Run All Cells**.

### Building Files

### MyST Website

## Repository Structure
```bash

```

## Data Sources

The datasets used in this project were published by the Berkeley Police Department through the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/). We credit the department for making these records publicly available.

| Dataset | Records used in the project |
| --- | --- |
| Collision Data (2011 to Current) | Reported traffic crashes, including road users involved, injury severity, and recorded collision factors. |
| Calls for Service | Dispatch records, including call type, source, priority, and disposition. |
| Crime Data | Recorded incidents and associated statutes. A single case can appear on multiple rows. |
| Use of Force | Recorded use-of-force entries, including force type, level, and subject and officer roles. |

The [data directory](data/) contains the dataset snapshots used in this project and the codebooks we prepared to document their fields. The analyses describe events captured in the department's records. Incidents that were never reported or recorded may be missing.


## Notebooks Overview
| Notebook | Description |
| --- | --- |
| [`analysis/roaduser_analysis.ipynb`](analysis/roaduser_analysis.ipynb) | Compares injury severity in reported 2024 Berkeley crashes by road-user involvement and examines recorded collision factors among crashes involving a car. |
| [`analysis/police_activity_trends.ipynb`](analysis/police_activity_trends.ipynb)  | Looks at the monthly, weekday, and hourly timing of police stops, calls for service, and reported crimes from Jan 2024 to Apr 2026, and tests if late night stops differ in how often the come from a call or end in an arrest. |


## Key Outputs and Figures
- **Road-user collision severity.** The [severity figure](outputs/images/roaduser_severity.png) compares the serious-or-fatal share across the three road-user groups. The accompanying tables summarize [severity among crashes involving a car](outputs/tables/car_involved_severity.csv), [factors recorded in serious or fatal crashes](outputs/tables/car_involved_severe_factors.csv), and [recorded factors by severity](outputs/tables/car_involved_factors_by_severity.csv).
- **Police activity timing.** The [monthly](outputs/images/monthly_police_activity.png), [weekday](outputs/images/weekday_police_activity.png), and [hourly](outputs/images/hourly_police_activity.png) graphs compare the share of stops, calls, and crimes in each time period. The [stops per 100 calls figure](outputs/images/stops_per_100_calls.png) shows the hours when stops are high relative to calls, and the [late night outcomes table](outputs/tables/late_night_stop_outcomes.csv) compares how often the stops from 9PM to 1AM came from a call or ended in an arrest.

## Notes
The `data/` directory contains the datasets used by the analysis notebooks. Reusable Python functions are in `functions/`, and their tests are in `tests/`. Generated figures and tables are saved in `outputs/images/` and `outputs/tables/`.

## License
The project code is licensed under the [BSD 3-Clause License](LICENSE). The datasets were published by the Berkeley Police Department. See [Data Sources](#data-sources) for attribution.