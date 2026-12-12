<a className="gh-badge" href="https://datahub.io/core/usa-education-budget-analysis"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

The US Department of Education's budget stayed under 1% of GDP every year from 1976 to 2019, then jumped to about 2% in 2021 and 2022 before turning negative in 2023. Yearly budget of the Department of Education from the White House budget's historical tables, in dollars and as a share of GDP; the latest figures are estimates.

## Data

Data comes from Office of Management and Budget, President’s Budget from white house official website on  https://www.whitehouse.gov/sites/whitehouse.gov/files/omb/budget/fy2018/hist05z2.xls

It consists of useful information about BUDGET AUTHORITY BY AGENCY in the range 1976–2022.

Gross Domestic Value(GDP) comes from DataHub http://datahub.io/core/gdp/r/gdp.csv since it is regularly updated and includes all country codes.

*Note that data in `data/budget.csv` starting 2017, the value is estimate value*

## Preparation

There are several steps have been done to get final data.

* We extracted budget and gdp data separately
* We merged and added new column `RATIO` which is calculated by `education expenditure / GDP`

Process is recorded and automated in python script:

```
# to get final data.csv
scripts/process.py
```

## License

Public Domain Dedication and License (PDDL)