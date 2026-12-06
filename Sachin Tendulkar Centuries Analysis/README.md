# Sachin Tendulkar: 100 International Centuries

A Power BI report built on the details of all 100 of Sachin Tendulkar's international centuries: score, strike rate, opponent, venue, result and more.

The charts below are drawn from the same CSV, to show what the data says.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./centuries_overview_dark.png">
  <img alt="Centuries by opponent and by year" src="./centuries_overview.png">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./format_comparison_dark.png">
  <img alt="Test versus ODI comparison" src="./format_comparison.png">
</picture>

## Findings

- **Split:** 51 Test centuries and 49 ODI centuries, 13,556 runs in total, an average of 135.6 per century.
- **Biggest scores:** 248 against Bangladesh (Test, 2004), then 241 against Australia (Test, 2004). His best ODI score is the 200 against South Africa in 2010.
- **Opponents:** Australia (20) and Sri Lanka (17) are the teams he scored most against, then South Africa (12).
- **Best year:** 1998, with 12 centuries. He scored 8 or more in 1996, 1999 and 2010 too.
- **Where:** 42 at home, 41 away and 17 at neutral venues, so the numbers are not a home-ground story.
- **Format:** Test centuries average 145.8 against 124.9 in ODIs. India won 67.3% of the ODIs in which he scored a century but only 39.2% of the Tests, since a Test also needs bowlers to take 20 wickets.
- **Man of the Match:** 45 of the 100 centuries.
- **Captain:** 13 of them came while he was captain.

## Files

| File | What it is |
|---|---|
| `Sachin Centuries.pbix` | The Power BI report |
| `Sachin_Tendulkar_Centuries.csv` | Source data (100 rows, 14 columns) |
| `Data Description.md` | Column details |
| `make_charts.py` | Draws the charts above from the CSV |

Open the `.pbix` file in [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free, Windows).

## Built with

Power BI for the report; Python (pandas, matplotlib) for the charts above. Redraw them with `python make_charts.py`.
