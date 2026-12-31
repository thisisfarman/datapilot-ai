import pandas as pd
from sklearn.model_selection import train_test_split

def train(model,target,df):
    if target not in df.columns:
        return f"Column '{target}' not found. Use one of: {list(df.columns)}"
    data=df.dropna(subset=[target])
    X=pd.get_dummies(data.drop(columns=[target])).fillna(0)
    Y=data[target]
    x_train,x_test,y_train,y_test=train_test_split(X,Y,test_size=0.2,random_state=42)
    model.fit(x_train,y_train)
    return model.score(x_test,y_test)
