# Clinical Laboratory Data Analysis Project

## Project Overview

This project demonstrates an end-to-end data analysis workflow using a simulated clinical laboratory dataset containing 200 laboratory records collected between January and June 2026.

The project explores laboratory workload, test frequency, patient demographics and data quality using Python and Microsoft Excel.

## Project Objectives

- Generate and structure a laboratory dataset.
- Identify and handle duplicate records.
- Investigate missing values and assess data quality.
- Perform exploratory data analysis (EDA).
- Analyse laboratory workload by department.
- Identify frequently performed laboratory tests.
- Examine patient age distribution and monthly workload.
- Create visualizations and an analytical dashboard.
- Export cleaned data and analytical summaries to CSV and Excel.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data analysis and programming |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Microsoft Excel | Reporting and presentation |
| Visual Studio Code | Development environment |

## Dataset Description

The dataset contains the following original fields:

- `Patient_ID`
- `Age`
- `Gender`
- `Department`
- `Test_Type`
- `Result`
- `Test_Date`

Two additional analytical columns were created:

- `Age_Group`
- `Month`

The dataset covers four laboratory departments:

- Haematology
- Biochemistry
- Microbiology
- Serology

It includes ten laboratory test categories.

**Note:** All records are simulated and do not represent actual patients or clinical results.

## Data Cleaning and Quality Assessment

The project deliberately introduced data-quality problems to practise cleaning techniques.

Key findings:

- Original records: 200
- Records after duplicate records were introduced: 203
- Exact duplicate records identified and removed: 3
- Final records: 200
- Remaining exact duplicate records: 0
- Missing values in the original patient fields: 4
- Missing values in the final analytical DataFrame: 5, including the derived `Age_Group` field

Missing values were preserved rather than replaced with invented patient information or laboratory results.

Additional validation checks found no negative laboratory results, no ages outside the intended range of 18–80, and no invalid department-test combinations among records with a recorded department.

## Key Analytical Findings

### 1. Department Workload

| Department | Records |
|---|---:|
| Haematology | 71 |
| Biochemistry | 50 |
| Serology | 41 |
| Microbiology | 37 |

Haematology recorded the highest workload.

One record had a missing department.

### 2. Laboratory Test Frequency

| Test Type | Records |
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

WBC was the most frequently recorded test.

### 3. Monthly Laboratory Workload

| Month | Records |
|---|---:|
| January | 28 |
| February | 25 |
| March | 39 |
| April | 38 |
| May | 38 |
| June | 32 |

March recorded the highest workload.

### 4. Patient Age Distribution

| Age Group | Records |
|---|---:|
| 18–30 | 38 |
| 31–45 | 53 |
| 46–60 | 41 |
| 61–80 | 67 |

The 61–80 age group had the highest representation.

One record had a missing age.

## Visualizations

The project includes the following charts:

1. Monthly Laboratory Workload
2. Laboratory Test Frequency
3. Department Workload
4. Clinical Laboratory Analytics Dashboard

## Project Files

| File | Description |
|---|---|
| `laboratory_project.py` | Main Python analysis script |
| `cleaned_laboratory_data.csv` | Exported cleaned dataset |
| `laboratory_analytics_report.xlsx` | Multi-worksheet Excel report |
| `monthly_laboratory_workload.png` | Monthly workload chart |
| `laboratory_test_frequency.png` | Test frequency chart |
| `department_workload.png` | Department workload chart |
| `laboratory_analytics_dashboard.png` | Four-panel analytics dashboard |

## Recommendations

- Monitor departmental workload to support resource allocation.
- Use test-frequency trends to support laboratory supply planning.
- Maintain routine checks for missing and duplicated records.
- Preserve original laboratory results and document any data corrections.
- Continue monitoring monthly workload as additional records become available.

## Limitations

This project uses simulated data. It does not establish actual clinical demand, diagnostic performance or patient outcomes.

Laboratory test units and validated clinical reference intervals were not established. The descriptive statistics should therefore not be used for clinical decision-making.

## Conclusion

This project demonstrates practical Python data analytics skills, including data generation, cleaning, validation, exploratory analysis, visualization and Excel reporting.

It represents a practical healthcare analytics portfolio project and demonstrates how data analysis can support laboratory workload monitoring and operational reporting.