
from langchain.tools import tool
from services.dataset_register import dataset_registry
import pandas as pd

@tool
def calculate_statistics(
    dataset_name: str,
    column: str
) -> dict:
    """Calculate descriptive statistics for a numeric column."""

    df = dataset_registry.get_dataset(dataset_name)

    if column not in df.columns:
        raise ValueError("Column not found")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError("Column must be numeric")

    series = df[column].dropna()

    return {
        "column": column,
        "count": int(series.count()),
        "mean": float(series.mean()),
        "median": float(series.median()),
        "std": float(series.std()),
        "min": float(series.min()),
        "max": float(series.max()),
        "q1": float(series.quantile(0.25)),
        "q3": float(series.quantile(0.75))
    }


@tool
def detect_outliers(
    dataset_name: str,
    column: str
) -> dict:
    """Detect outliers using the IQR method."""

    df = dataset_registry.get_dataset(dataset_name)

    if column not in df.columns:
        raise ValueError("Column not found")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError("Column must be numeric")

    series = df[column].dropna()

    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers = series[
        (series < lower) | (series > upper)
    ]

    return {
        "lower_bound": float(lower),
        "upper_bound": float(upper),
        "outlier_count": len(outliers),
        "outlier_values": outliers.head(100).tolist()
    }
