import pandas as pd
from langchain_core.tools import tool
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier,RandomForestRegressor
from services.dataset_register import dataset_registry
from ml_models.helpers import train
@tool
def inspect_data(dataset_name:str)->str:
    """See the columns and sample rows. Call this first."""
    dataset=dataset_registry.get_dataset(dataset_name)
    
    return f"{dataset.dtypes}\n{dataset.head()}"

@tool
def run_regression(target:str,dataset_name:str)->str:
    """Predict a number, like marks or price."""
    dataset=dataset_registry.get_dataset(dataset_name)

    return f"Model: RandomForestRegressor | Target: {target} | R2 score: {train(RandomForestRegressor(), target, dataset)}"

@tool
def run_classification(target: str,dataset_name:str) -> str:
    """Predict a category, like pass/fail or yes/no."""
    dataset=dataset_registry.get_dataset(dataset_name)

    return f"Model: RandomForestClassifier | Target: {target} | R2 score: {train(RandomForestClassifier(), target, dataset)}"

import pandas as pd

@tool
def predict_value(target: str, dataset_name: str, values: dict) -> str:
    """Predict a number for one new row, e.g. marks for a new student.
    values holds the inputs, like {"hours_studied": 7, "attendance": 80, "sleep_hours": 7}."""
    dataset = dataset_registry.get_dataset(dataset_name)
    data = dataset.dropna(subset=[target])
    features = data.drop(columns=[target])

    missing = [c for c in features.columns if c not in values]
    if missing:
        return f"Please give values for: {missing}"

    X = pd.get_dummies(features).fillna(0)
    model = RandomForestRegressor(random_state=42).fit(X, data[target])

    new_row = pd.get_dummies(pd.DataFrame([values])).reindex(columns=X.columns, fill_value=0)
    return (f"Model: RandomForestRegressor | Predicted {target}: {model.predict(new_row)[0]:.1f} "
        f"| Dataset average: {data[target].mean():.1f}")



    
    
