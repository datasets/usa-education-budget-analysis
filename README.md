<a className="gh-badge" href="https://datahub.io/core/usa-education-budget-analysis"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

The Supreme Court struck down student loan forgiveness in 2023, and wiping its cost off the books took the US Department of Education's budget to minus $100 billion. The year before it was a record $565 billion. Yearly budget authority of the Department of Education from the White House budget's historical tables, in dollars and as a share of GDP, 1976 to 2025.

## Data

Budget figures come from the Office of Management and Budget's [Historical Tables](https://www.whitehouse.gov/omb/budget/historical-tables/), Table 5.2 (Budget Authority by Agency), taken from the latest President's Budget each year; the current copy is the FY2027 edition (2026), which has actual figures to 2025 and estimates to 2031. Budget authority is what Congress allows an agency to commit, not what it spends in the year. A negative figure means earlier commitments were cancelled or cut, not that the Department took in money. Most of the 2021 jump was pandemic money for schools: in the same edition's Table 5.1, budget authority for elementary, secondary and vocational education went from $43 billion in 2019 to $296 billion in 2021. The 2022 jump was in higher education ($519 billion), mostly the cost of the student loan payment pause and the 2022 loan forgiveness plan being booked; 2023 turned negative when that forgiveness cost was reversed after the Supreme Court struck the plan down.

GDP comes from DataHub's [GDP dataset](https://datahub.io/core/gdp) (World Bank), in current US dollars.

- `data/data.csv`: Department of Education budget authority, US GDP (both in millions of dollars) and the ratio, for years with both figures (1976 to 2025). Budget years are federal fiscal years (October to September); GDP is by calendar year.
- `data/budget-education.csv`: Department of Education budget authority by year, including the OMB estimates for later years.
- `data/budget.csv`: budget authority for every agency in Table 5.2; years after the latest actual year are estimates.

## Preparation

There are several steps have been done to get final data.

* We extracted budget and gdp data separately
* We merged and added new column `RATIO` which is calculated by `education budget authority / GDP`, in percent

Process is recorded and automated in python script:

```
# to get final data.csv
scripts/process.py
```

## License

Public Domain Dedication and License (PDDL). The budget figures are a work of the US federal government, in the public domain. The GDP figures are the World Bank's, licensed [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by): please credit the World Bank.