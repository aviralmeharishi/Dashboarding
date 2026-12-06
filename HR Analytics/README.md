# HR Analytics Dashboard

A Power BI dashboard on employee attrition: who leaves, from which role, at which salary and after how many years.

![HR Analytics dashboard](./dashboard-preview.png)

The screenshot has the **Sales** department selected. The slicer at the top switches between Human Resources, Research & Development and Sales.

## Sales department (as in the screenshot)

| Metric | Value |
|---|---|
| Employees | 446 |
| Left the company | 92 |
| Attrition rate | 20.63% |
| Average age | 37 |
| Average monthly salary | 7.0K |
| Average years at company | 7.28 |

Of the 92 who left, 57 were Sales Executives, 33 Sales Representatives and 2 Managers. Salary matters: 43 of them earned up to 5K a month and only 2 earned above 15K.

## Whole company (from the CSV, 1,470 employees)

- **Attrition rate:** 16.1% overall. Sales (20.6%) and Human Resources (19.0%) are above Research & Development (13.8%).
- **Roles:** Sales Representatives leave the most, at about 40%. Managers and Research Directors leave the least.
- **Overtime:** 30.5% of employees working overtime left, against 10.4% of the rest.
- **Salary:** those who left earned about 4.8K a month on average, those who stayed about 6.8K. In the up-to-5K slab 21.8% left, in the 15K+ slab 3.8%.
- **Tenure:** leavers had spent about 5.1 years at the company, stayers 7.4.

## Data note

The original CSV had 1,480 rows with 10 employee IDs listed twice: 7 exact copies, and 3 that differed only in years with current manager. The first row of each was kept, so the CSV now has 1,470 employees, one row each. Refresh the `.pbix` (Home → Refresh) to see the dashboard on the cleaned file.

## Files

| File | What it is |
|---|---|
| `HR Analytics Dashboarding.pbix` | The Power BI report |
| `HR_Analytics.csv` | Source data |
| `Data Description.md` | Column details |
| `dashboard-preview.png` | Screenshot of the report |

Open the `.pbix` file in [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free, Windows).

## Built with

Power BI: data model, DAX measures and visuals.

## Ideas for next

- Predict attrition with a classification model.
- Add a satisfaction and work-life-balance page.
