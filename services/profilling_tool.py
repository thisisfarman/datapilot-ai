
from langchain.tools import tool
from services.dataset_register import dataset_registry


@tool
def profile_dataset(dataset_name: str) -> dict:
    """Generate a complete basic dataset profile."""

    df = dataset_registry.get_dataset(dataset_name)

    return {
        "dataset": dataset_name,
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "memory_usage_bytes": int(
            df.memory_usage(deep=True).sum()
        ),
        "column_details": {
            col: {
                "dtype": str(df[col].dtype),
                "missing": int(df[col].isnull().sum()),
                "unique": int(df[col].nunique())
            }
            for col in df.columns
        }
    }


@tool
def get_missing_values(dataset_name: str) -> dict:
    """Get missing value counts for every column."""

    df = dataset_registry.get_dataset(dataset_name)

    return {
        col: int(df[col].isnull().sum())
        for col in df.columns
    }


@tool
def get_duplicate_count(dataset_name: str) -> dict:
    """Count duplicate records in the dataset."""

    df = dataset_registry.get_dataset(dataset_name)

    return {
        "dataset": dataset_name,
        "duplicate_count": int(df.duplicated().sum())
    }
