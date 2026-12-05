# MohKart Sales Dashboard

A Power BI dashboard on 100,000 online electronics orders across 49 Indian cities, from January 2020 to April 2024.

![MohKart dashboard](./dashboard-preview.png)

## At a glance

| Metric | Value |
|---|---|
| Customers | 63.29K |
| Revenue | 6.88 billion (shown as 7bn on the card) |
| Cities | 49 |
| Products | 49 |
| Average browsing time | 10.01 minutes |

Revenue is Price x Quantity of each order.

## What the dashboard shows

**Products.** Television brings the most revenue (1.23bn), then Laptop (0.97bn) and Smartphone (0.47bn). Gaming Console and Drone complete the top five.

**Quantity.** By units sold the order changes: Wireless Earbuds (11.9K), E-book Reader, Smartwatch, SD Card and Earbuds. High-value items win on revenue, small accessories win on volume.

**Months.** January (678M) and March (670M) are the strongest months, and the second half of the year is flatter, at 520M to 570M per month.

**Day of month.** Adding up the same day across all years, revenue sits between roughly 130M and 250M, with the last days of a month dropping because fewer months have them.

**Cities.** Revenue is spread out. The top city, Surat, brings 156M, and the next four (Lucknow, Gwalior, Dhanbad, Mysore) are within 6M of each other, so no single city dominates.

**Devices.** Orders are split almost equally: Desktop 33.66%, Tablet 33.23%, Mobile 33.10% of revenue. There is no clear mobile-first or desktop-first pattern.

**Customers.** The biggest single customer (ID 13156) spent about 3M.

## Files

| File | What it is |
|---|---|
| `dashboard.pbix` | The Power BI report |
| `Data Set.csv` | Source data (100,000 rows) |
| `Data Description.md` | Column details |
| `Disclaimer.md` | Notes about the assignment this was built for |
| `dashboard-preview.png` | Screenshot of the report |

Open the `.pbix` file in [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free, Windows).

## Built with

Power BI: data model, DAX measures, map and charts.
