
import pandas as pd
import json

def load_dataset(file_path):

    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)

    elif file_path.endswith(".xlsx"):
        df = pd.read_excel(file_path)

    else:
        raise ValueError("Unsupported file format")

    return df


def profile_dataset(df):
    audit_results = []

    print("DATASET PROFILE")
    print("--------------------")

    print("Number of rows:", df.shape[0])
    print("Number of columns:", df.shape[1])

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)
    print("\nCHECKING DATA TYPES")

    for column in df.columns:
        print(f"{column}: {df[column].dtype}")

    print("\nCHECKING INVALID NUMERIC VALUES")

    for column in df.columns:

        if column in ["Name"]:
            continue

        converted_column = pd.to_numeric(df[column], errors="coerce")

        invalid_count = (
        df[column].notna() & converted_column.isna()
    ).sum()

        if invalid_count > 0:
           print(f"WARNING: {column} contains {invalid_count} invalid values.")

           audit_results.append({
            "type": "Invalid Numeric Values",
            "column": column,
            "count": int(invalid_count),
            "severity": "Warning"
        })

        else:
          print(f"{column}: No invalid values found.")

    print("\nDATA QUALITY WARNINGS")

    missing_values = df.isnull().sum()

    for column, count in missing_values.items():
       if count > 0:
          print(f"WARNING: {column} has {count} missing values.")

          audit_results.append({
          "type": "Missing Values",
          "column": column,
          "count": int(count),
          "severity": "Warning"
    })

   

    duplicate_count = df.duplicated().sum()

    print("\nDuplicate Rows:", duplicate_count)

    if duplicate_count > 0:
        print(f"WARNING: Dataset contains {duplicate_count} duplicate rows.")

        audit_results.append({
            "type": "Duplicate Rows",
            "column": "All",
            "count": int(duplicate_count),
            "severity": "Warning"
        })
    else:
        print("No duplicate rows found.")

    print("\nCHECKING DUPLICATE COLUMNS")

    duplicate_columns = df.columns[df.columns.duplicated()].tolist()

    if duplicate_columns:
        print("WARNING: Duplicate columns found:", duplicate_columns)

        audit_results.append({
            "type": "Duplicate Columns",
            "columns": duplicate_columns,
            "severity": "Warning"
        })
    else:
        print("No duplicate columns found.")

    numeric_data = df.apply(pd.to_numeric, errors="coerce")
    numeric_data = numeric_data.dropna(axis=1, how="all")

    print("\nNumerical Summary:")
    print(numeric_data.describe())

    print("\nCHECKING NEGATIVE VALUES")

    numeric_columns = numeric_data.columns[
        numeric_data.notna().any()
    ]

    for column in numeric_columns:
        negative_count = (numeric_data[column] < 0).sum()

        if negative_count > 0:
            print(f"WARNING: {column} contains {negative_count} negative values.")

            audit_results.append({
                "type": "Negative Values",
                "column": column,
                "count": int(negative_count),
                "severity": "Warning"
            })
        else:
            print(f"{column}: No negative values found.")

    print("\nCHECKING OUTLIERS")

    for column in numeric_columns:
        Q1 = numeric_data[column].quantile(0.25)
        Q3 = numeric_data[column].quantile(0.75)

        IQR = Q3 - Q1

        lower_limit = Q1 - 1.5 * IQR
        upper_limit = Q3 + 1.5 * IQR

        outliers = numeric_data[
            (numeric_data[column] < lower_limit) |
            (numeric_data[column] > upper_limit)
        ]

        if len(outliers) > 0:
            print(f"WARNING: {column} contains {len(outliers)} potential outliers.")

            audit_results.append({
                "type": "Potential Outliers",
                "column": column,
                "count": int(len(outliers)),
                "severity": "Warning"
            })
        else:
            print(f"{column}: No outliers found.")

    print("\nCHECKING AGE VALUES")

    if "Age" in df.columns:
        age_values = pd.to_numeric(df["Age"], errors="coerce")

        suspicious_ages = (
            (age_values < 0) |
            (age_values > 100)
        )

        suspicious_count = suspicious_ages.sum()

        if suspicious_count > 0:
            print(f"WARNING: Age contains {suspicious_count} suspicious values.")

            audit_results.append({
                "type": "Suspicious Age Values",
                "column": "Age",
                "count": int(suspicious_count),
                "severity": "Warning"
            })
        else:
            print("No suspicious age values found.")

    return audit_results    


if __name__ == "__main__":

    df = load_dataset("test_dataset.csv")

    print("\nLOADED DATASET:")
    print(df)

    results = profile_dataset(df)
    warning_count = sum(
    1 for issue in results
    if issue["severity"] == "Warning"
)

    error_count = sum(
    1 for issue in results
    if issue["severity"] == "Error"
)

    quality_score = max(0, 100 - (warning_count * 10) - (error_count * 20))

    print("\nSAVED AUDIT RESULTS:")
    print(results)
    report = {
    "dataset_summary": {
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "total_issues": len(results),
        "quality_score": quality_score
    },

    "data_types": {
        column: str(dtype)
        for column, dtype in df.dtypes.items()
    },

    "audit_findings": results
}

    with open("audit_report.json", "w") as file:
      json.dump(report, file, indent=4)

    print("\nAudit report saved successfully!")
    

