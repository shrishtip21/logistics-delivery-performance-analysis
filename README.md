# Logistics Delivery Performance Analysis

**Week 1 – Data Analytics Internship | Yuva Intern**  
**Prepared by:** Shrishti Pandey

## Project Overview

This project analyzes logistics delivery performance using the publicly available **DataCo SMART Supply Chain for Big Data Analysis** dataset.

The Week 1 technical task focuses on:

- Understanding the logistics dataset
- Checking data quality
- Measuring late-delivery risk
- Comparing actual and scheduled shipping time
- Creating a shipping-delay feature
- Producing basic visualizations
- Establishing a foundation for later predictive analytics

> **Important:** No internal Yuva Intern dataset was provided for this Week 1 task. Therefore, this repository uses the public DataCo SMART Supply Chain dataset as a case-study dataset. The results should not be interpreted as Yuva Intern's internal operational results.

## Dataset

Official source:

https://data.mendeley.com/datasets/8gx2fvg2k6/5

The dataset was published by Fabian Constante, Fernando Silva and António Pereira and is available under CC BY 4.0.

The official record describes the dataset as covering supply-chain activities including provisioning, production, sales and commercial distribution.

The main CSV is approximately 91.5 MB, so it is **not included in this repository**. Download it from the official source and place it inside the `data/` folder.

Expected filename:

`DataCoSupplyChainDataset.csv`

## Project Structure

```text
logistics-delivery-performance-analysis/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── README.md
│
├── notebooks/
│   └── week1_logistics_analysis.ipynb
│
├── src/
│   └── data_analysis.py
│
└── outputs/
    └── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/logistics-delivery-performance-analysis.git
cd logistics-delivery-performance-analysis
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the dataset

Download `DataCoSupplyChainDataset.csv` from the official Mendeley Data page and put it in:

```text
data/DataCoSupplyChainDataset.csv
```

### 5. Run the analysis

```bash
python src/data_analysis.py
```

The script creates charts in the `outputs/` folder and prints the main KPIs.

## Week 1 KPIs

The public dataset has been used to establish these baseline measures:

| KPI | Baseline |
|---|---:|
| Raw records | 180,519 |
| Variables | 53 |
| Late-delivery risk | 45.17% |
| Not-late records | 54.83% |
| Average actual shipping time | 3.498 days |
| Average scheduled shipping time | 2.932 days |
| Average schedule gap | 0.566 days |

These values are case-study findings from the public dataset and are not Yuva Intern company metrics.

## Planned Next Steps

1. Detailed EDA by shipping mode, market and region
2. Feature engineering
3. Leakage-safe late-delivery prediction
4. Regression for shipping-time estimation
5. Model evaluation
6. Logistics optimization and recommendations

## Technical Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook
- Scikit-learn (planned for later modeling)

## References

Constante, F., Silva, F., & Pereira, A. (2019). *DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS*. Mendeley Data, Version 5. DOI: 10.17632/8gx2fvg2k6.5.

Official dataset:
https://data.mendeley.com/datasets/8gx2fvg2k6/5
