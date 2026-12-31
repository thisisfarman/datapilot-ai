
from langchain.tools import tool
from services.dataset_register import dataset_registry

import pandas as pd
@tool
def join_datasets(
    left_dataset: str,
    right_dataset: str,
    left_key: str,
    right_key: str,
    join_type: str = "inner"
) -> dict:
    """Join two datasets using matching columns."""

    left_df = dataset_registry.get_dataset(left_dataset)
    right_df = dataset_registry.get_dataset(right_dataset)

    if left_key not in left_df.columns:
        raise ValueError("Left join key not found")

    if right_key not in right_df.columns:
        raise ValueError("Right join key not found")

    if join_type not in ["inner", "left", "right", "outer"]:
        raise ValueError("Invalid join type")

    result = left_df.merge(
        right_df,
        left_on=left_key,
        right_on=right_key,
        how=join_type,
        suffixes=("_left", "_right")
    )

    return {
        "left_dataset": left_dataset,
        "right_dataset": right_dataset,
        "join_type": join_type,
        "result_rows": len(result),
        "columns": list(result.columns),
        "data": result.head(1000).to_dict(orient="records")
    }
