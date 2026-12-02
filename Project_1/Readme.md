# 📊 Retail Sales Tableau Dashboard

A Tableau dashboard built on a retail sales dataset, covering profit, cost, product and customer views across 5 worksheets combined into one dashboard.

---

## 🖼️ Dashboard Preview

Add your dashboard screenshot to the `images/` folder as `Screenshot.png`, then it will show here:

![Retail Sales dashboard](images/Screenshot.png)

---

## 📁 Files

| File | What it is |
|---|---|
| `Book2.twb` | The Tableau workbook (5 worksheets, 1 dashboard) |
| `images/` | Dashboard screenshots |

> ⚠️ `Book2.twb` is an unpackaged workbook: it stores the layout and queries, **not the data**. It reads from `Retail_Sales_Dataset_100K.xlsx` (sheet `Sales_Data`), which was a local file on the author's machine. Add that file to this folder, or re-point the data source in Tableau (**Data → Edit Data Source**), before opening.

---

## 📐 Workbook structure

| Sheet | Chart type | Measure shown |
|---|---|---|
| `Sheet 1` | Line | Profit |
| `Sheet 2` | Bar / automatic | Total Cost |
| `Sheet 3` | Pie | – |
| `Sheet 4` | Map (generated latitude) | – |
| `Sheet 5` | Bar / automatic | Profit |
| `Dashboard 1` | All sheets combined | – |

### Key fields in the data source

| Group | Fields |
|---|---|
| Orders | `Order ID`, `Order Date`, `Ship Date`, `Delivery Date`, `Delivery Days`, `Order Status`, `Return Reason` |
| Products | `Product ID`, `Product Name`, `Sub Category`, `Unit Cost`, `Unit Price MRP` |
| Customers | `Customer ID`, `Customer Age`, `Customer Gender`, `Customer Segment`, `Loyalty Member`, `Customer Rating` |
| Sales | `Gross Sales`, `Discount Pct`, `Discount Amount`, `Net Sales`, `Total Cost`, `NF Margin`, `Promo Code`, `Festival Season` |
| Channel and location | `Sales Channel`, `Store ID`, `Sales Rep ID`, `City Tier`, `Payment Method`, `Shipping Mode`, `Shipping Cost` |

---

## 💡 Key Insights

_Add your findings here once the dashboard is finalised._

---

## 🛠️ Tools

![Tableau](https://img.shields.io/badge/Tableau-E97627?style=for-the-badge&logo=tableau&logoColor=white)
![Excel](https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
