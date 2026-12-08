import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
# Set random seeds for reproducibility

np.random.seed(42)
random.seed(42)

print("Clinical Laboratory Data Analysis Project")
print("Project environment ready.")
print("Pandas version:", pd.__version__)
print("NumPy version:", np.__version__)
# Generate 200 patient identifiers
patient_ids = [f"LAB{str(i).zfill(3)}" for i in range(1, 201)]

print("Total patient IDs:", len(patient_ids))
print("First 5 patient IDs:", patient_ids[:5])
print("Last 5 patient IDs:", patient_ids[-5:])
# Generate patient demographics
ages = np.random.randint(18, 81, size=200)

genders = random.choices(
    ["Male", "Female"],
    weights=[45, 55],
    k=200
)

print("\nPatient Demographics:")
print("Total ages generated:", len(ages))
print("First 10 ages:", ages[:10])

print("\nTotal genders generated:", len(genders))
print("First 10 genders:", genders[:10])
# Generate laboratory departments
departments = random.choices(
    ["Haematology", "Biochemistry", "Microbiology", "Serology"],
    weights=[35, 30, 20, 15],
    k=200
)

print("\nLaboratory Departments:")
print("Total department records:", len(departments))
print("First 10 departments:", departments[:10])

# Count records generated for each department
print("\nDepartment distribution:")
print(pd.Series(departments).value_counts())
# Generate laboratory test types

test_types = []

for department in departments:

    if department == "Haematology":
        test = random.choice(["Haemoglobin", "WBC", "Platelet Count"])

    elif department == "Biochemistry":
        test = random.choice(["Glucose", "Creatinine", "ALT"])

    elif department == "Microbiology":
        test = random.choice(["Urine Culture", "Stool Culture"])

    elif department == "Serology":
        test = random.choice(["HIV Screening", "Hepatitis B Screening"])

    test_types.append(test)


print("\nLaboratory Test Types:")
print("Total test records:", len(test_types))
print("First 10 test types:", test_types[:10])

print("\nTest type distribution:")
print(pd.Series(test_types).value_counts())
# Generate laboratory test results

results = []

for test in test_types:

    if test == "Haemoglobin":
        result = round(random.uniform(5, 18), 2)

    elif test == "WBC":
        result = round(random.uniform(2, 20), 2)

    elif test == "Platelet Count":
        result = round(random.uniform(50, 500), 2)

    elif test == "Glucose":
        result = round(random.uniform(2, 20), 2)

    elif test == "Creatinine":
        result = round(random.uniform(30, 250), 2)

    elif test == "ALT":
        result = round(random.uniform(5, 200), 2)

    elif test in ["Urine Culture", "Stool Culture"]:
        result = round(random.uniform(0, 100), 2)

    elif test in ["HIV Screening", "Hepatitis B Screening"]:
        result = random.choice([0, 1])

    results.append(result)


print("\nLaboratory Results:")
print("Total results generated:", len(results))
print("First 10 results:", results[:10])
print("Minimum result:", min(results))
print("Maximum result:", max(results))
# Generate laboratory test dates

start_date = datetime(2026, 1, 1)

test_dates = [
    start_date + timedelta(days=random.randint(0, 179))
    for _ in range(200)
]

print("\nLaboratory Test Dates:")
print("Total dates generated:", len(test_dates))
print("First 10 dates:", test_dates[:10])
print("Earliest date:", min(test_dates))
print("Latest date:", max(test_dates))
# Combine all generated data into one DataFrame

laboratory_data = {
    "Patient_ID": patient_ids,
    "Age": ages,
    "Gender": genders,
    "Department": departments,
    "Test_Type": test_types,
    "Result": results,
    "Test_Date": test_dates
}

df = pd.DataFrame(laboratory_data)

# Display the dataset
print("\nLaboratory Dataset:")
print(df.head(10))

# Inspect dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Inspect column information
print("\nDataset Information:")
df.info()
# Save an untouched copy of the original dataset

raw_df = df.copy()

print("\nOriginal dataset preserved.")
print("Raw dataset shape:", raw_df.shape)
# Introduce missing values

df.loc[5, "Age"] = np.nan
df.loc[12, "Result"] = np.nan
df.loc[25, "Department"] = np.nan
df.loc[40, "Gender"] = np.nan

# Introduce duplicate records

df = pd.concat([df, df.iloc[[10, 20, 30]]], ignore_index=True)

print("\nDataset after introducing data-quality problems:")
print("New dataset shape:", df.shape)
# Assess missing values

print("\nMissing Values Per Column:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

print("\nPercentage of Missing Values:")
print((df.isnull().sum() / len(df) * 100).round(2))

print("\nRows Containing Missing Values:")
print(df[df.isnull().any(axis=1)])
# Investigate duplicate records

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nDuplicate Records:")
print(df[df.duplicated()])

print("\nDuplicate Patient IDs:")
print(df[df.duplicated(subset=["Patient_ID"], keep=False)]
      .sort_values("Patient_ID"))
# Remove exact duplicate records

df_clean = df.drop_duplicates().copy()

print("\nDuplicate Removal Summary:")
print("Original working dataset:", df.shape)
print("Cleaned dataset:", df_clean.shape)

print("\nRemaining duplicate rows:")
print(df_clean.duplicated().sum())
# Create a working copy for missing-value handling

final_df = df_clean.copy()

print("\nMissing Values Before Final Cleaning:")
print(final_df.isnull().sum())

print("\nTotal Missing Values:")
print(final_df.isnull().sum().sum())

print("\nFinal Dataset Shape:")
print(final_df.shape)
# Validate patient ages

print("\nAge Validation:")
print("Minimum age:", final_df["Age"].min())
print("Maximum age:", final_df["Age"].max())
print("Ages below 18:", (final_df["Age"] < 18).sum())
print("Ages above 100:", (final_df["Age"] > 100).sum())



# Validate laboratory test results

print("\nResult Validation:")
print("Minimum result:", final_df["Result"].min())
print("Maximum result:", final_df["Result"].max())
print("Negative results:", (final_df["Result"] < 0).sum())
# Check department and test-type consistency

valid_tests = {
    "Haematology": ["Haemoglobin", "WBC", "Platelet Count"],
    "Biochemistry": ["Glucose", "Creatinine", "ALT"],
    "Microbiology": ["Urine Culture", "Stool Culture"],
    "Serology": ["HIV Screening", "Hepatitis B Screening"]
}

# Identify records with invalid department-test combinations

invalid_records = final_df[
    final_df.apply(
        lambda row: (
            pd.notna(row["Department"])
            and row["Test_Type"] not in valid_tests.get(row["Department"], [])
        ),
        axis=1
    )
]

print("\nDepartment-Test Consistency Check:")
print("Invalid department-test combinations:", len(invalid_records))

print("\nInvalid Records:")
print(invalid_records)
# Laboratory workload by department

department_workload = (
    final_df["Department"]
    .value_counts()
)

print("\nLaboratory Workload by Department:")
print(department_workload)

print("\nDepartment Workload Percentages:")
print((department_workload / department_workload.sum() * 100).round(2))
# Laboratory test frequency

test_frequency = final_df["Test_Type"].value_counts()

print("\nLaboratory Test Frequency:")
print(test_frequency)

print("\nTest Frequency Percentages:")
print((test_frequency / test_frequency.sum() * 100).round(2))
# Patient age analysis

print("\nPatient Age Analysis:")

print("Average age:", round(final_df["Age"].mean(), 2))
print("Median age:", final_df["Age"].median())
print("Youngest patient:", final_df["Age"].min())
print("Oldest patient:", final_df["Age"].max())

# Create age groups

final_df["Age_Group"] = pd.cut(
    final_df["Age"],
    bins=[17, 30, 45, 60, 80],
    labels=["18-30", "31-45", "46-60", "61-80"]
)

print("\nPatient Distribution by Age Group:")
print(final_df["Age_Group"].value_counts().sort_index())
# Extract month from test date

final_df["Month"] = final_df["Test_Date"].dt.month_name()

# Count laboratory records by month

monthly_workload = final_df["Month"].value_counts()

# Arrange months in calendar order

month_order = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June"
]

monthly_workload = monthly_workload.reindex(month_order, fill_value=0)

print("\nMonthly Laboratory Workload:")
print(monthly_workload)

print("\nHighest workload month:")
print(monthly_workload.idxmax())

print("\nLowest workload month:")
print(monthly_workload.idxmin())
# Laboratory result analysis by test type

result_analysis = final_df.groupby("Test_Type")["Result"].agg(
    Test_Count="count",
    Average_Result="mean",
    Highest_Result="max",
    Lowest_Result="min"
).round(2)

print("\nLaboratory Result Analysis by Test Type:")
print(result_analysis)
import matplotlib.pyplot as plt

# Create monthly workload chart

plt.figure(figsize=(10, 6))

plt.bar(
    monthly_workload.index,
    monthly_workload.values
)

plt.title("Monthly Laboratory Workload - 2026")
plt.xlabel("Month")
plt.ylabel("Number of Laboratory Records")

plt.grid(axis="y", linestyle="--", alpha=0.5)

# Add values above each bar
for i, value in enumerate(monthly_workload.values):
    plt.text(i, value + 0.5, str(value), ha="center")

plt.tight_layout()

plt.savefig(
    "monthly_laboratory_workload.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
# Laboratory Test Frequency Chart

plt.figure(figsize=(12, 6))

plt.bar(
    test_frequency.index,
    test_frequency.values
)

plt.title("Laboratory Test Frequency - 2026")
plt.xlabel("Laboratory Test")
plt.ylabel("Number of Tests")

plt.xticks(rotation=45, ha="right")

for i, value in enumerate(test_frequency.values):
    plt.text(i, value + 0.3, str(value), ha="center")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig(
    "laboratory_test_frequency.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
# Department Workload Chart

plt.figure(figsize=(10, 6))

plt.bar(
    department_workload.index,
    department_workload.values
)

plt.title("Laboratory Workload by Department - 2026")
plt.xlabel("Department")
plt.ylabel("Number of Records")

for i, value in enumerate(department_workload.values):
    plt.text(i, value + 0.5, str(value), ha="center")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

plt.savefig(
    "department_workload.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
# Create a four-panel laboratory analytics dashboard

fig, axes = plt.subplots(2, 2, figsize=(16, 11))

# Chart 1: Monthly workload
axes[0, 0].bar(monthly_workload.index, monthly_workload.values)
axes[0, 0].set_title("Monthly Laboratory Workload")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Number of Records")

# Chart 2: Test frequency
axes[0, 1].bar(test_frequency.index, test_frequency.values)
axes[0, 1].set_title("Laboratory Test Frequency")
axes[0, 1].set_xlabel("Test Type")
axes[0, 1].set_ylabel("Number of Tests")
axes[0, 1].tick_params(axis="x", rotation=45)

# Chart 3: Department workload
axes[1, 0].bar(department_workload.index, department_workload.values)
axes[1, 0].set_title("Department Workload")
axes[1, 0].set_xlabel("Department")
axes[1, 0].set_ylabel("Number of Records")

# Chart 4: Patient age distribution
age_distribution = final_df["Age_Group"].value_counts().sort_index()

axes[1, 1].bar(age_distribution.index.astype(str), age_distribution.values)
axes[1, 1].set_title("Patient Age Distribution")
axes[1, 1].set_xlabel("Age Group")
axes[1, 1].set_ylabel("Number of Patients")

# Overall dashboard title
fig.suptitle(
    "Clinical Laboratory Analytics Dashboard - 2026",
    fontsize=16
)

# Improve layout
plt.tight_layout(pad=3.0)

# Save dashboard
plt.savefig(
    "laboratory_analytics_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
# Export cleaned laboratory dataset

final_df.to_csv(
    "cleaned_laboratory_data.csv",
    index=False
)

print("\nCleaned Dataset Export:")
print("CSV file saved successfully.")
print("Total records exported:", len(final_df))
# Create Excel analytical report

with pd.ExcelWriter("laboratory_analytics_report.xlsx") as writer:

    # Sheet 1: Cleaned Laboratory Data
    final_df.to_excel(
        writer,
        sheet_name="Cleaned Data",
        index=False
    )

    # Sheet 2: Department Workload
    department_workload.rename("Record_Count").to_frame().to_excel(
        writer,
        sheet_name="Department Workload"
    )

    # Sheet 3: Test Frequency
    test_frequency.rename("Test_Count").to_frame().to_excel(
        writer,
        sheet_name="Test Frequency"
    )

    # Sheet 4: Monthly Workload
    monthly_workload.rename("Record_Count").to_frame().to_excel(
        writer,
        sheet_name="Monthly Workload"
    )

    # Sheet 5: Test Result Analysis
    result_analysis.to_excel(
        writer,
        sheet_name="Test Result Analysis"
    )

    # Sheet 6: Age Distribution
    age_distribution.rename("Patient_Count").to_frame().to_excel(
        writer,
        sheet_name="Age Distribution"
    )

print("\nExcel Report Export:")
print("Excel workbook saved successfully.")
# Final project summary statistics

print("\n" + "=" * 50)
print("CLINICAL LABORATORY PROJECT - FINAL SUMMARY")
print("=" * 50)

print("\nDataset:")
print("Total records:", len(final_df))
print("Total columns:", final_df.shape[1])

print("\nData Quality:")
print("Missing values:", final_df.isnull().sum().sum())
print("Duplicate records:", final_df.duplicated().sum())

print("\nDepartment Workload:")
print(department_workload)

print("\nTest Frequency:")
print(test_frequency)

print("\nMonthly Workload:")
print(monthly_workload)

print("\nAge Distribution:")
print(age_distribution)

print("\nTest Result Analysis:")
print(result_analysis)

print("\nProject summary completed.")
