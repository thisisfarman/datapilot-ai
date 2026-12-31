from langchain.tools import tool
from services.dataset_register import dataset_registry
@tool
def list_datasets() -> dict:
    """List all CSV datasets currently uploaded by the user."""

    datasets = dataset_registry.list_datasets()

    result = {}

    for name in datasets:
        df = dataset_registry.get_dataset(name)

        result[name] = {
            "rows": len(df),
            "columns": len(df.columns),
            "column_names": df.columns.tolist()
        }

    return result


@tool
def analyze_dataset(dataset_name: str) -> dict:
    """Analyze an uploaded CSV dataset including shape, missing values,
    duplicates, numerical statistics and potential outliers."""

    df = dataset_registry.get_dataset(dataset_name)

    numeric_df = df.select_dtypes(include="number")

    missing = df.isnull().sum().to_dict()

    statistics = numeric_df.describe().to_dict()

    outliers = {}

    for column in numeric_df.columns:

        q1 = numeric_df[column].quantile(0.25)
        q3 = numeric_df[column].quantile(0.75)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        count = (
            (numeric_df[column] < lower) |
            (numeric_df[column] > upper)
        ).sum()

        outliers[column] = int(count)

    return {
        "dataset": dataset_name,
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "missing_values": {
            k: int(v) for k, v in missing.items()
        },
        "duplicate_records": int(df.duplicated().sum()),
        "numerical_statistics": statistics,
        "potential_outliers": outliers
    }
