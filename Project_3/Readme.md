# 📊 Tableau Analytics — Calculated Fields, Parameters & Advanced Visualizations

A hands-on Tableau project exploring data analysis techniques and interactive features using the **India Sales Data 2025** dataset. This project demonstrates calculated fields, dynamic parameters, product grouping, bins, sets, and advanced visualizations to transform raw sales data into meaningful analytical views.

![Tableau](https://img.shields.io/badge/Tableau-E97627?style=for-the-badge&logo=tableau&logoColor=white)
![Excel](https://img.shields.io/badge/Data-Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![Worksheets](https://img.shields.io/badge/Worksheets-12-blue?style=for-the-badge)
![Analytics](https://img.shields.io/badge/Focus-Advanced%20Analytics-purple?style=for-the-badge)

---

## 🖼️ Preview

<div align="center">

<img src="images/Screenshot 2026-12-11 125459.png" alt="Tableau calculated fields and category-wise sales analysis" width="100%">

</div>

---

## 📁 Files

| File | What it is |
|---|---|
| `Combined_Tableau_No_Duplicate_First_Sheet_FIXED.twbx` | Packaged Tableau workbook containing the combined analytics work |
| `Groups_Bins.twbx` | Workbook exploring groups and bins |
| `Groups_Bins_Sets_Tree_Bubble.twbx` | Workbook covering groups, bins, sets, treemaps and bubble charts |
| `PARAMETER_CALCULATED_FIELD_TABLEAU.twb` | Tableau workbook demonstrating calculated fields and dynamic parameters |
| `India Sales Data 2025.xlsx` | Excel dataset used by the workbooks |
| `images/` | Screenshots of the Tableau work |

---

## 📐 Worksheets & Concepts

The project contains 12 worksheet tabs covering the following concepts:

| # | Worksheet | Concept | What it demonstrates |
|---|---|---|---|
| 1 | **Product Groups** | Groups | Organising products into meaningful categories |
| 2 | **Sales Bins** | Bins | Creating sales ranges for distribution analysis |
| 3 | **Groups and Bins** | Groups & Bins | Combining grouped dimensions and numerical ranges |
| 4 | **Sets in Tableau** | Sets | Creating subsets of data for focused comparisons |
| 5 | **Heat Map Chart** | Heat Map | Visualising patterns and differences using colour |
| 6 | **Tree Map** | Treemap | Comparing category or product contributions through nested areas |
| 7 | **Bubble Chart** | Bubble Chart | Comparing values using differently sized circles |
| 8 | **Sheet 8** | Supporting Worksheet | Additional worksheet included in the combined workbook |
| 9 | **01_Calculated_Fields** | Calculated Fields | Creating new analytical measures using formulas |
| 10 | **02_Measure_Selection** | Parameters | Switching dynamically between Sales, Profit and Quantity |
| 11 | **03_Top_N_Products** | Top N Analysis | Dynamically selecting the top-performing products |
| 12 | **04_Category_Selection** | Parameters & Filters | Analysing a selected product category |

---

## ⚙️ Advanced Tableau Features

### 1. Calculated Fields

The project uses calculated fields to derive additional business metrics.

**Total Amount**
```text
[Quantity] * [Unit Price] * (1 - [Discount])
```

**Profit Margin**
```text
SUM([Profit]) / SUM([Sales])
```

**Performance Status**
```text
IF [Profit] >= 0 THEN
    "Profitable"
ELSE
    "Loss"
END
```

### 2. Dynamic Measure Selection

A parameter allows users to switch between three measures:

- Sales
- Profit
- Quantity

**Selected Measure**
```text
CASE [Parameters].[Select Measure]
WHEN "Sales" THEN SUM([Sales])
WHEN "Profit" THEN SUM([Profit])
WHEN "Quantity" THEN SUM([Quantity])
END
```

### 3. Dynamic Top N Analysis

The Top N parameter allows users to select a ranking limit from 5 to 20.

```text
RANK_DENSE(SUM([Sales]), 'desc') <= [Top N]
```

### 4. Category Selection

A category parameter allows the analysis to focus on a selected category:

- Clothing
- Electronics
- Furniture
- Office Supplies

---

## 💡 Key Observations

- **Electronics** generates the highest total amount in the calculated-fields view.
- **Furniture** is the second-largest category in that view.
- The calculated amount provides an additional way to evaluate product sales after discounts.
- Dynamic measure selection makes it possible to compare sales, profit and quantity without creating separate views for every measure.
- Top N parameters make product ranking analysis flexible.
- Groups, bins and sets provide different ways to organise and segment data.
- Heat maps, treemaps and bubble charts offer alternative approaches to visualising category and product performance.

---

## 🗃️ Data Source

| | |
|---|---|
| **File** | `India Sales Data 2025.xlsx` |
| **Sheet** | `Sales Data` |
| **Records** | 1,000 orders |
| **Columns** | 17 |
| **Format** | Microsoft Excel |

### Important Fields

| Field | Purpose |
|---|---|
| `Order ID` | Identifying individual orders |
| `Order Date` | Time-based analysis |
| `Customer Name` | Customer-level analysis |
| `Segment` | Customer segmentation |
| `State` / `City` | Geographic analysis |
| `Region` | Regional comparisons |
| `Category` / `Sub-Category` | Product classification |
| `Product Name` | Product-level analysis |
| `Quantity` | Units sold |
| `Unit Price` | Product pricing |
| `Discount` | Discount calculations |
| `Sales` | Revenue analysis |
| `Profit` | Profitability analysis |
| `Payment Mode` | Payment analysis |

> **Dataset Note:** This is synthetic sample data created for analytical practice. It does not represent actual customers or real business transactions.

---

## 🛠️ How to Open

1. Install Tableau Desktop or Tableau Public.
2. Open the desired `.twbx` workbook directly.
3. For the `.twb` workbook, ensure `India Sales Data 2025.xlsx` is available.
4. If Tableau asks for the data source, reconnect it to the Excel file.
5. Explore the worksheet tabs and interact with the available parameters.

---

## 🎯 Project Objective

The objective of this project is to develop practical knowledge of Tableau's analytical capabilities, moving beyond basic charts into calculated fields, dynamic parameters, data segmentation and advanced visualisation techniques.

