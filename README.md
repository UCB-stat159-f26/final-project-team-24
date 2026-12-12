# Public Safety in Berkeley

This project uses data from the **Berkeley Police Transparency Hub** to examine patterns in reported incidents, police activity, and traffic injury outcomes. The main report (`main.ipynb`) brings together four analyses that explore how these patterns vary by incident type, time, location, and who was involved.

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-team-24/main?urlpath=lab)

Click the Binder badge to launch an interactive version of the project and reproduce the analyses without installing dependencies locally.

## Getting Started

### Prerequisites
- Git
- Conda
- GNU Make (version 4.3 or later)

### Clone the Repository

```bash
git clone https://github.com/UCB-stat159-f26/final-project-team-24.git
cd final-project-team-24
```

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
To automatically generate the analysis figures and tables and execute the main report, run:

```bash
make all
```

To remove generated outputs, run:

```bash
make clean
```

### Running Tests

To run the tests for the reusable analysis functions:

```bash
conda activate proj3-environment
python -m pytest tests/
```

### MyST Website
The full project report and individual analyses are available on our [project website](https://ucb-stat159-f26.github.io/final-project-team-24/), hosted through GitHub Pages and generated using MyST.

## Repository Structure
```text
final-project-team-24/
├── .github/workflows/    # GitHub Pages deploy workflow
├── analysis/             # Individual analysis notebooks
├── data/                 # Datasets and codebooks
├── functions/            # Reusable Python functions
├── tests/                # Function tests
├── outputs/
│   ├── images/           # Generated figures
│   └── tables/           # Generated summary tables
├── main.ipynb            # Main project report
├── contributions.md      # Author contributions and reflections
├── environment.yml       # Conda environment configuration
├── Makefile              # Analysis automation
├── myst.yml              # Website configuration
├── ai-documentation.txt  # AI usage documentation
├── .gitignore
├── README.md
└── LICENSE
```

## Data Sources

The datasets used in this project were published by the Berkeley Police Department through the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/). We credit the department for making these records publicly available.

| Dataset | Records used in the project |
| --- | --- |
| Collision Data (2011 to Current) | Reported traffic crashes, including road users involved, injury severity, and recorded collision factors. |
| Calls for Service | Dispatch records, including call type, source, priority, and disposition. |
| Crime Data | Recorded incidents and associated statutes. A single case can appear on multiple rows. |
| Use of Force | Recorded use-of-force entries, including force type, level, and subject and officer roles. |
| Stop Data | Recorded police stops, including stop timing, reasons, and outcomes. |

The [data directory](data/) contains the dataset snapshots used in this project and the codebooks we prepared to document their fields. The analyses describe events captured in the department's records. Incidents that were never reported or recorded may be missing.


## Notebooks Overview
| Notebook | Description |
| --- | --- |
| [`analysis/roaduser_analysis.ipynb`](analysis/roaduser_analysis.ipynb) | Compares injury severity in reported 2024 Berkeley crashes by road-user involvement and examines recorded collision factors among crashes involving a car. |
| [`analysis/police_activity_trends.ipynb`](analysis/police_activity_trends.ipynb)  | Looks at the monthly, weekday, and hourly timing of police stops, calls for service, and reported crimes from Jan 2024 to Apr 2026, and tests if late night stops differ in how often they come from a call or end in an arrest. |
| [`analysis/use_of_force_analysis.ipynb`](analysis/use_of_force_analysis.ipynb) | Examines the most common force types and levels and compares use-of-force patterns across subject age, race, year, and location. |
| [`analysis/call_source_by_type.ipynb`](analysis/call_source_by_type.ipynb) | Identifies the five most common call types among records labeled `911 Call` or `Telephone` and calculates each source's share within each call type. |


## Key Outputs and Figures
- **Road-user collision severity.** The [severity figure](outputs/images/roaduser_severity.png) compares the serious-or-fatal share across the three road-user groups. The accompanying tables summarize [severity among crashes involving a car](outputs/tables/car_involved_severity.csv), [factors recorded in serious or fatal crashes](outputs/tables/car_involved_severe_factors.csv), and [recorded factors by severity](outputs/tables/car_involved_factors_by_severity.csv).
- **Police activity timing.** The [monthly](outputs/images/monthly_police_activity.png), [weekday](outputs/images/weekday_police_activity.png), and [hourly](outputs/images/hourly_police_activity.png) graphs compare the share of stops, calls, and crimes in each time period. The [stops per 100 calls figure](outputs/images/stops_per_100_calls.png) shows the hours when stops are high relative to calls, and the [late night outcomes table](outputs/tables/late_night_stop_outcomes.csv) compares how often the stops from 9PM to 1AM came from a call or ended in an arrest.
- **Use-of-force patterns.** The [force types figure](outputs/images/use_of_force_types.png) shows the most commonly recorded force types. The [force levels by age figure](outputs/images/force_levels_by_age.png) compares force severity across age groups, while the [force types by year figure](outputs/images/force_types_by_year.png) examines changes over time. The accompanying tables summarize [force levels by age](outputs/tables/force_levels_by_age.csv), [use of force by race](outputs/tables/force_by_race.csv), [force types by year](outputs/tables/force_types_by_year.csv), and [force types by block address](outputs/tables/force_types_by_block.csv).
- **Call sources by call type.** The [call source figure](outputs/images/call_source_by_type.png) compares the shares of `911 Call` and `Telephone` records within each of the five most common call types. The share recorded as `911 Call` ranged from 0.6% for Audible Alarm to 93.2% for Wireless 911.

## Notes
The `data/` directory contains the datasets used by the analysis notebooks. Reusable Python functions are in `functions/`, and their tests are in `tests/`. Generated figures and tables are saved in `outputs/images/` and `outputs/tables/`.

## License
The project code is licensed under the [BSD 3-Clause License](LICENSE). The datasets were published by the Berkeley Police Department. See [Data Sources](#data-sources) for attribution.