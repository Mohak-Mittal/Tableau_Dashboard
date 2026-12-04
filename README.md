<div align="center">

# 📊 Tableau Dashboard Projects

### Raw data in. Interactive insights out.

**2 projects · 2 datasets · 1 workflow**

![Tableau](https://img.shields.io/badge/Tableau-E97627?style=for-the-badge&logo=tableau&logoColor=white)
![Excel](https://img.shields.io/badge/Data_Source-Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Projects](https://img.shields.io/badge/Projects-2-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

</div>

---

## 🚀 What's This Repo?

A growing collection of Tableau projects, each one taking a raw dataset and turning it into **an interactive dashboard that actually tells you something.**

The first project analyses a **retail sales dataset** and answers five questions on one screen: how profit moves over time, where costs sit by sales channel, who generates the profit, where sales come from geographically, and which cities balance volume and profit best. Each project folder has its own README covering the data source, the charts, and what to watch out for.

---

## 🎞️ Dashboard Preview

<div align="center">

<img src="assets/dashboard-slideshow.gif" alt="Animated slideshow of the Tableau dashboards" width="100%">

</div>

<br>

<div align="center">

<table>
  <tr>
    <td align="center">
      <a href="Project_1/"><img src="Project_1/images/Screenshot.png" alt="Retail Sales Tableau dashboard" width="200"></a>
      <br><sub><b>🛍️ Retail Sales</b></sub>
    </td>
  </tr>
</table>

<sub>Click any dashboard to open its project.</sub>

</div>

---

## 🔄 The Workflow

<div align="center">

| 🗑️ **Raw Data** | ➜ | 🔌 **Connect** | ➜ | 📐 **Worksheets** | ➜ | 📊 **Dashboard** | ➜ | 💡 **Insights** |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Excel dataset | | Link it to Tableau | | One chart per question | | Combine and filter | | Findings and caveats |

</div>

---

## 🗂️ The Projects

| | Project | Industry | Dataset | What it shows |
|---|---|---|---|---|
| 🛍️ | [**Retail Sales**](Project_1/) | Retail | `Retail_Sales_Dataset_100K.xlsx` | Profit trend, channel costs, gender split, sales by state, city performance |
| 📈 | [**India Sales Analytics**](Project_2/) 🚧 | Sales | `India_Sales_Data_2025.xlsx` (synthetic) | In progress: category, monthly, top 10, location, share and sales vs profit views |

---

## 🔥 Highlights From Each Project

<details>
<summary><b>🛍️ Project 1 — Retail Sales</b></summary>

<br>

<a href="Project_1/"><img src="Project_1/images/Screenshot.png" alt="Retail Sales Tableau dashboard" width="100%"></a>

- **Profit By Quarter** tracks profit over time to show trend and seasonality.
- **Total Cost By Channels** compares what each sales channel costs against its share of profit.
- **Profit By Gender** splits profit by customer gender (records with an `Unknown` gender are excluded).
- **Gross Sales By State** maps where sales come from.
- **Quantity And Profit By City** plots units sold against profit to spot high-volume, low-profit cities.

</details>

---

## 🛠️ Skills Showcased

![Tableau](https://img.shields.io/badge/Tableau_Desktop-E97627?style=flat-square)
![Worksheets](https://img.shields.io/badge/Worksheet_Design-1F77B4?style=flat-square)
![Dashboards](https://img.shields.io/badge/Dashboard_Layout-E34F26?style=flat-square)
![Maps](https://img.shields.io/badge/Geographic_Maps-2ea44f?style=flat-square)
![Charts](https://img.shields.io/badge/Line_Pie_Bar_Scatter-F2C811?style=flat-square&logoColor=black)
![Filters](https://img.shields.io/badge/Filters-8250DF?style=flat-square)
![Dates](https://img.shields.io/badge/Date_Aggregation-00A6A6?style=flat-square)
![Storytelling](https://img.shields.io/badge/Data_Storytelling-FF6F61?style=flat-square)

---

## 📂 Repo Structure

```
Tableau_Dashboard/
├── 📁 .github/workflows/   ⚙️ Rebuilds the slideshow when a screenshot changes
├── 📁 assets/              🎞️ dashboard-slideshow.gif
├── 📁 Project_1/           🛍️ Retail sales
│   ├── 📄 Readme.md
│   ├── 📊 Book1.twb
│   └── 📁 images/          🖼️ Screenshot.png
├── 📁 Project_2/           📈 India sales analytics (in progress)
│   ├── 📄 Readme.md
│   ├── 📗 India_Sales_Data_2025.xlsx
│   └── 📁 images/
├── 🐍 make_slideshow.py    Builds the GIF from every Project_*/images/Screenshot.png
└── 📄 README.md
```

Each project folder contains the Tableau workbook, its own README, and an `images/` folder with a dashboard screenshot.

---

## ⚡ Quick Start

1. Pick a project folder.
2. Read its README for the data source, charts and caveats.
3. Put the dataset (`.xlsx`) next to the workbook. `.twb` files store the layout, not the data.
4. Open the `.twb` in Tableau Desktop or Tableau Public, and point the data source to the Excel file if prompted.
5. Use the filters on the dashboard to explore the data yourself.

---

## 🎞️ How The Slideshow Updates

The GIF at the top is built automatically. To add or change a slide:

1. Save a dashboard screenshot as `Project_N/images/Screenshot.png`.
2. Push it to GitHub.
3. The **Build dashboard slideshow** action runs `make_slideshow.py` and commits the new `assets/dashboard-slideshow.gif`.

Each slide is captioned with the project number and the title from that project's README. With only one project the GIF shows a single still; every new project adds a slide with a crossfade. You can also run it by hand with `pip install pillow` then `python make_slideshow.py`.

---

## 👤 Author

**Mohak Mittal** · [GitHub](https://github.com/Mohak-Mittal)

<div align="center">

⭐ If you found this useful, drop a star on the repo!

</div>
