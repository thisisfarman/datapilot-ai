
from langchain.tools import tool
from services.dataset_register import dataset_registry

import pandas as pd
@tool
def export_csv(dataset_name: str) -> dict:
    """Export an uploaded dataset as CSV content."""

    df = dataset_registry.get_dataset(dataset_name)

    return {
        "filename": dataset_name,
        "csv_content": df.to_csv(index=False)
    }


@tool
def export_excel(dataset_name: str) -> dict:
    """Export an uploaded dataset as Excel content."""

    import io

    df = dataset_registry.get_dataset(dataset_name)

    buffer = io.BytesIO()

    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False)

    return {
        "filename": dataset_name.replace(".csv", ".xlsx"),
        "excel_content": buffer.getvalue().hex()
    }
