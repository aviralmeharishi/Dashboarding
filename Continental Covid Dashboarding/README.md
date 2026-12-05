# Continental COVID Dashboard

A Power BI dashboard that compares COVID-19 across continents and countries, using the Our World in Data dataset.

![Continental COVID dashboard](https://github.com/user-attachments/assets/4bd42f08-1b4c-4246-92ff-79c9d17f699b)

## What the dashboard shows

- **Cases by month and year:** the surges of each wave at a glance.
- **Daily trend:** a day-level line chart to spot sudden spikes.
- **Cases by location:** countries compared with horizontal bars (China, India and South Korea among them).
- **Map view:** case numbers on a world map for geographic comparison.
- **Socio-economic cards:** average population density (760.7), GDP per capita ($23.4K), life expectancy (74.4 years) and age (30.4 years).
- **Continent slicer:** every card and chart updates for the selected continent.

## Dataset

- **Source:** [Our World in Data, COVID-19](https://ourworldindata.org/coronavirus)
- **Granularity:** daily data per country, a snapshot downloaded once (it does not refresh by itself)
- **Columns used:** location, date, total and new cases, total and new deaths, population, population density, median age, GDP per capita, life expectancy and continent. See `Data Description.md`.

The CSV is not stored here because the Power BI file is already about 18 MB. Download it from the link above if you want to rebuild the report.

## Questions it helps answer

- Which months and years saw the biggest surges?
- How did the continents compare?
- Do GDP, age and population density relate to COVID impact?
- Which countries added the most new cases?

## Files

| File | What it is |
|---|---|
| `Continental COVID Dashboarding Project.pbix` | The Power BI report |
| `Data Description.md` | Column details |

Open the `.pbix` file in [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free, Windows).

## Built with

Power BI: data model, DAX measures, map and charts.
