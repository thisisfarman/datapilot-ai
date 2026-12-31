
from langchain.tools import tool
from services.dataset_register import dataset_registry
import pandas as pd

@tool
def filter_data(
    dataset_name: str,
    column: str,
    operator: str,
    value: str
) -> dict:
    """Filter dataset rows using a supported comparison operator."""

    df = dataset_registry.get_dataset(dataset_name)

    if column not in df.columns:
        raise ValueError("Column not found")

    if operator not in [">", "<", ">=", "<=", "==", "!="]:
        raise ValueError("Invalid operator")

    series = df[column]

    if pd.api.types.is_numeric_dtype(series):
        value = float(value)
    elif pd.api.types.is_datetime64_any_dtype(series):
        value = pd.to_datetime(value)
    else:
        value = str(value)

    operations = {
        ">": lambda: series > value,
        "<": lambda: series < value,
        ">=": lambda: series >= value,
        "<=": lambda: series <= value,
        "==": lambda: series == value,
        "!=": lambda: series != value
    }

    result = df[operations[operator]()].head(1000)

    return {
        "count": len(result),
        "data": result.to_dict(orient="records")
    }


@tool
def aggregate_data(
    dataset_name: str,
    group_by: str,
    target_column: str,
    operation: str = "sum"
) -> dict:
    """Group dataset and calculate an aggregation."""

    df = dataset_registry.get_dataset(dataset_name)

    if group_by not in df.columns:
        raise ValueError("Group column not found")

    if target_column not in df.columns:
        raise ValueError("Target column not found")

    if operation not in ["sum", "mean", "count", "min", "max"]:
        raise ValueError("Unsupported aggregation")

    result = (
        df.groupby(group_by)[target_column]
        .agg(operation)
        .reset_index()
    )

    return {
        "data": result.to_dict(orient="records")
    }


@tool
def sort_data(
    dataset_name: str,
    column: str,
    ascending: bool = True
) -> dict:
    """Sort dataset by a specified column."""

    df = dataset_registry.get_dataset(dataset_name)

    if column not in df.columns:
        raise ValueError("Column not found")

    result = df.sort_values(
        by=column,
        ascending=ascending
    ).head(1000)

    return {
        "data": result.to_dict(orient="records")
    }
