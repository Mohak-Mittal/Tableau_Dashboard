# 📊 Retail Sales Tableau Dashboard

An interactive Tableau dashboard built on a **retail sales dataset** (`Retail_Sales_Dataset_100K.xlsx`). It answers five questions in one view: how profit moves over time, where costs sit by channel, who generates profit, where sales come from geographically, and which cities balance volume and profit best.

![Tableau](https://img.shields.io/badge/Tableau-E97627?style=for-the-badge&logo=tableau&logoColor=white)
![Excel](https://img.shields.io/badge/Data-Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![Sheets](https://img.shields.io/badge/Worksheets-5-blue?style=for-the-badge)
![Dashboard](https://img.shields.io/badge/Dashboards-1-orange?style=for-the-badge)

---

## 🖼️ Dashboard Preview

<div align="center">

<img src="images/Screenshot.png" alt="Retail Sales Tableau dashboard" width="100%">

</div>

---

## 📁 Files

| File | What it is |
|---|---|
| `Book2.twb` | Tableau workbook: 5 worksheets combined into 1 dashboard |
| `images/` | Dashboard screenshots |

> ⚠️ `Book2.twb` is an unpackaged workbook, so it stores the layout and queries, **not the data**. It reads from `Retail_Sales_Dataset_100K.xlsx` (sheet `Sales_Data`). Place that file in this folder, or re-point the data source in Tableau (**Data → Edit Data Source**), before opening.

---

## 📐 Dashboard Contents

The dashboard (`Dashboard 1`) is a fixed-width 1600 px layout containing five worksheets:

| # | Worksheet | Chart | What it shows |
|---|---|---|---|
| 1 | **Profit By Quarter** | Line | Total profit by order quarter, to show trend and seasonality |
| 2 | **Total Cost By Channels** | Bar | Total cost per sales channel, labelled with each channel's share of profit |
| 3 | **Profit By Gender** | Pie | Each customer gender's share of total profit (records with an `Unknown` gender are filtered out) |
| 4 | **Gross Sales By State** | Map | Gross sales per state, shaded by value |
| 5 | **Quantity And Profit By City** | Scatter | Units sold (x) against profit (y), one point per city |

---

## 🗃️ Data Source

| | |
|---|---|
| **File** | `Retail_Sales_Dataset_100K.xlsx` |
| **Sheet** | `Sales_Data` |
| **Connection** | Excel, loaded as a Tableau extract |

### Fields used in this dashboard

| Field | Type | Used in |
|---|---|---|
| `Order Date` | Date | Profit By Quarter (grouped by quarter) |
| `Profit` | Measure | Quarter, Channel, Gender and City views |
| `Total Cost` | Measure | Total Cost By Channels |
| `Sales Channel` | Dimension | Total Cost By Channels |
| `Customer Gender` | Dimension | Profit By Gender (filter excludes `Unknown`) |
| `Gross Sales` | Measure | Gross Sales By State |
| `State` | Geographic | Gross Sales By State |
| `City` | Geographic | Quantity And Profit By City |
| `Quantity` | Measure | Quantity And Profit By City |

The data source contains more fields than the dashboard uses, including `Net Sales`, `Discount Pct`, `Customer Segment`, `Loyalty Member`, `Customer Rating`, `Delivery Days`, `Order Status` and `Return Reason`, which are available for further analysis.

---

## 💡 Key Insights

_Fill these in from your finished dashboard. Suggested prompts, one per chart:_

- **Trend:** Which quarter had the highest and lowest profit, and is there a seasonal pattern?
- **Channels:** Which sales channel costs the most, and does it also earn the largest share of profit?
- **Gender:** How is profit split between customer groups?
- **Geography:** Which states drive the most gross sales?
- **Cities:** Which cities sell high volume but earn low profit, and which are the opposite?

---

## 🛠️ How to Open

1. Install Tableau Desktop or Tableau Public.
2. Put `Retail_Sales_Dataset_100K.xlsx` in this folder.
3. Open `Book2.twb` and, if prompted, point the data source to the Excel file.
4. Go to **Dashboard 1**.

---

## ⚠️ Notes

- Records with `Customer Gender = Unknown` are excluded from the gender pie chart only, so its profit total will not match the other charts.
- The map uses Tableau's built-in geocoding of `State`, so states that Tableau can't recognise won't plot.
