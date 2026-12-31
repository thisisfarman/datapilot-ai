
from typing import Dict
import pandas as pd


class DatasetRegistry:

    def __init__(self):
        self.datasets: Dict[str, pd.DataFrame] = {}

    def add_dataset(self, name: str, dataframe: pd.DataFrame):
        self.datasets[name] = dataframe

    def get_dataset(self, name: str):
        if name not in self.datasets:
            raise ValueError(f"Dataset {name} not found")

        return self.datasets[name]

    def list_datasets(self):
        return list(self.datasets.keys())

    def delete_dataset(self, name: str):
        if name in self.datasets:
            del self.datasets[name]

    def clear(self):
        self.datasets.clear()
    def has_dataset(self, name):
        return name in self.datasets


dataset_registry = DatasetRegistry()
