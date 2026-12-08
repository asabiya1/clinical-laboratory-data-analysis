# Clinical Laboratory Data Analysis

An end-to-end data analysis project using **Python, Pandas, NumPy, Matplotlib, and Excel** to explore laboratory workload, test frequency, patient demographics, and data quality.

## Project Overview

This project demonstrates how Python can be used to clean, validate, analyze, and visualize clinical laboratory data.

A synthetic dataset containing 200 laboratory test records was generated and analyzed across four laboratory departments over six months.

The analysis focuses on identifying workload patterns, understanding test distribution, examining patient age groups, and evaluating data quality.

## Project Highlights

| Metric | Result |
|---|---:|
| Final laboratory records | 200 |
| Initial records before duplicate removal | 203 |
| Duplicate records removed | 3 |
| Laboratory departments | 4 |
| Laboratory test categories | 10 |
| Analysis period | January–June 2026 |
| Missing values in final dataset | 5 |
| Visualizations produced | 4 |
| Excel report worksheets | 6 |

## Technologies Used

- **Python** – Data generation and analysis
- **Pandas** – Data manipulation, cleaning, grouping, and aggregation
- **NumPy** – Numerical operations and reproducible random data generation
- **Matplotlib** – Data visualization
- **Excel / OpenPyXL** – Report generation and spreadsheet formatting
- **Git and GitHub** – Version control and project hosting

## Dataset Description

The synthetic dataset contains the following fields:

| Column | Description |
|---|---|
| Patient_ID | Unique patient identifier |
| Age | Patient age |
| Gender | Patient gender |
| Department | Laboratory department |
| Test_Type | Laboratory test performed |
| Result | Simulated test result |
| Test_Date | Date the test was performed |

### Laboratory Departments

- Haematology
- Biochemistry
- Microbiology
- Serology

### Test Categories

- Haemoglobin
- WBC
- Platelet Count
- Glucose
- Creatinine
- ALT
- Urine Culture
- Stool Culture
- HIV Screening
- Hepatitis B Screening

## Data Cleaning and Preparation

The following data preparation activities were performed:

1. Generated 200 synthetic laboratory records.
2. Introduced missing values to simulate real-world data quality challenges.
3. Added three duplicate records to test duplicate detection.
4. Identified and removed the three exact duplicate records.
5. Preserved the original dataset before cleaning.
6. Examined missing values across the dataset.
7. Created age groups using Pandas `pd.cut()`.
8. Extracted month names from test dates.
9. Validated age ranges, negative results, and department-test combinations.

### Data Quality Findings

- Initial records: 203
- Exact duplicate records removed: 3
- Final records: 200
- Missing values in the final DataFrame: 5
- Remaining duplicate records: 0

The five missing values consist of one missing value each in Age, Gender, Department, Result, and the derived Age_Group column.

Missing laboratory results were not imputed or replaced with artificial measurements.

## Exploratory Data Analysis and Key Findings

### 1. Department Workload

| Department | Number of Records |
|---|---:|
| Haematology | 71 |
| Biochemistry | 50 |
| Serology | 41 |
| Microbiology | 37 |
| **Total classified** | **199** |

Haematology recorded the highest workload, followed by Biochemistry, Serology, and Microbiology.

One record had a missing department value.

### 2. Laboratory Test Frequency

| Test | Frequency |
|---|---:|
| WBC | 28 |
| Platelet Count | 22 |
| HIV Screening | 21 |
| Stool Culture | 21 |
| ALT | 21 |
| Haemoglobin | 21 |
| Hepatitis B Screening | 20 |
| Glucose | 20 |
| Urine Culture | 16 |
| Creatinine | 10 |

WBC was the most frequently recorded test, while Creatinine had the lowest recorded frequency.

### 3. Monthly Laboratory Workload

| Month | Number of Records |
|---|---:|
| January | 28 |
| February | 25 |
| March | 39 |
| April | 38 |
| May | 38 |
| June | 32 |
| **Total** | **200** |

March recorded the highest workload, while February recorded the lowest.

### 4. Patient Age Distribution

| Age Group | Number of Records |
|---|---:|
| 18–30 | 38 |
| 31–45 | 53 |
| 46–60 | 41 |
| 61–80 | 67 |
| **Total classified** | **199** |

The 61–80 age group had the highest number of records, followed by the 31–45 age group.

One record had a missing age.

## Visualizations

The project produced four visualizations to communicate the findings.

### 1. Laboratory Analytics Dashboard

A combined dashboard presenting monthly workload, test frequency, department workload, and patient age distribution.

![Laboratory Analytics Dashboard](laboratory_analytics_dashboard.png)

### 2. Department Workload

A comparison of laboratory workload across the four departments.

![Department Workload](department_workload.png)

### 3. Laboratory Test Frequency

A visualization of the frequency of the ten laboratory test categories.

![Laboratory Test Frequency](laboratory_test_frequency.png)

### 4. Monthly Laboratory Workload

A visualization of laboratory workload trends from January to June 2026.

![Monthly Laboratory Workload](monthly_laboratory_workload.png)

## Test Result Analysis

The project also examined test-result counts, averages, minimum values, and maximum values for each test category.

These calculations were performed using Pandas `groupby()` and `agg()`.

The analysis was retained in the Excel report under the **Test Result Analysis** worksheet.

Because different test categories use different measurement scales, their numerical results were analyzed separately rather than treated as directly comparable.

## Recommendations and Operational Insights

Based on the synthetic workload analysis:

1. **Workload planning:** Haematology and Biochemistry may require closer attention when planning departmental workload and resource allocation.
2. **Monthly monitoring:** March recorded the highest workload, suggesting that monthly workload monitoring can help identify changes in service demand.
3. **Test demand monitoring:** WBC and Platelet Count were among the most frequently recorded tests. Monitoring test frequency can support operational planning.
4. **Data quality improvement:** Missing patient and test information should be investigated and addressed at the point of data entry.
5. **Continuous reporting:** Regular dashboards can help laboratory managers monitor workload distribution and identify operational patterns.

These are illustrative operational insights from synthetic data, not conclusions about an actual laboratory.

## Project Files

```text
clinical-laboratory-data-analysis/
│
├── README.md
├── laboratory_project.py
├── cleaned_laboratory_data.csv
├── laboratory_analytics_report.xlsx
│
├── laboratory_analytics_dashboard.png
├── department_workload.png
├── laboratory_test_frequency.png
├── monthly_laboratory_workload.png
│
└── .gitignore
```

## Excel Report

The project generated an Excel workbook named `laboratory_analytics_report.xlsx` containing six worksheets:

1. Cleaned Data
2. Department Workload
3. Test Frequency
4. Monthly Workload
5. Test Result Analysis
6. Age Distribution

## Limitations

- The dataset is entirely synthetic and does not contain real patient records.
- The generated test results are simulated values and are not clinical measurements.
- Culture results use simplified numerical scores.
- HIV and Hepatitis B screening results use simplified binary numerical codes.
- No clinical reference ranges or diagnostic interpretations were applied.
- The analysis covers a simulated six-month period and should not be interpreted as evidence of actual laboratory performance.

**This project is for data analytics learning and portfolio demonstration only. It must not be used for clinical decision-making.**

## Conclusion

This project demonstrates an end-to-end Python data analysis workflow, including synthetic data generation, data cleaning, validation, exploratory data analysis, aggregation, visualization, and Excel reporting.

It also demonstrates the practical application of Python and data analytics techniques to a healthcare laboratory context.

---

**Tools:** Python | Pandas | NumPy | Matplotlib | Excel | Git | GitHub

**Project Repository:** [Clinical Laboratory Data Analysis](https://github.com/asabiya1/clinical-laboratory-data-analysis)