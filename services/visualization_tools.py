
from langchain.tools import tool
import plotly.express as px

from services.dataset_register import dataset_registry
import pandas as pd

@tool
def generate_chart(
    dataset_name: str,
    chart_type: str,
    x_column: str,
    y_column: str = ""
) -> dict:
    """Generate a chart from an uploaded dataset."""

    df = dataset_registry.get_dataset(dataset_name)

    if x_column not in df.columns:
        raise ValueError("X column not found")

    if y_column and y_column not in df.columns:
        raise ValueError("Y column not found")

    if chart_type == "bar":
        fig = px.bar(
            df,
            x=x_column,
            y=y_column or None
        )

    elif chart_type == "line":
        fig = px.line(
            df,
            x=x_column,
            y=y_column or None
        )

    elif chart_type == "scatter":
        if not y_column:
            raise ValueError("Y column required")

        fig = px.scatter(
            df,
            x=x_column,
            y=y_column
        )

    elif chart_type == "histogram":
        fig = px.histogram(
            df,
            x=x_column
        )

    elif chart_type == "box":
        fig = px.box(
            df,
            x=x_column,
            y=y_column or None
        )

    elif chart_type == "pie":
        if not y_column:
            raise ValueError("Pie chart requires Y column")

        fig = px.pie(
            df,
            names=x_column,
            values=y_column
        )

    else:
        raise ValueError("Unsupported chart type")

    return {
        "chart_type": chart_type,
        "x_column": x_column,
        "y_column": y_column,
        "figure_json": fig.to_json()
    }
