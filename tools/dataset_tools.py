from langchain.tools import tool
from services.dataset_register import dataset_registry
@tool
def list_datasets()->dict:
    "List all CSV datasets currently uploaded"
    datasets=dataset_registry.list_datasets()
    return{
       'count':len(datasets) ,
       'datasets':datasets
    }
    
@tool
def get_dataset_info(dataset_name:str)->dict:
    "Get dataset shape,columns and data types"
    df=dataset_registry.get_dataset(dataset_name)
    return{
        'dataset':dataset_name,
        'rows':len(df),
        'columns_count':len(df.columns),
        "columns":
            {
                col:str(dtype) for col,dtype in df.dtypes.items()
            }
    }
    
    
@tool
def get_data_preview(dataset_name:str,limit:int=5)->dict:
    
    """Preview the first few rows of a dataset."""

    df = dataset_registry.get_dataset(dataset_name)

    limit = max(1, min(limit, 100))

    return {
        "dataset": dataset_name,
        "data": df.head(limit).to_dict(orient="records")
        }
    