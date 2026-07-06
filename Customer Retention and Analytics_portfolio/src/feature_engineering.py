
import numpy as np
import pandas as pd

def create_features(df):
    df['tenure_group'] = pd.cut(df['tenure'],
                               bins=[0,12,24,48,60,np.inf],
                               labels=['0-1yr','1-2yr','2-4yr','4-5yr','5+yr'])

    df['avg_monthly_spend'] = df['TotalCharges'] / (df['tenure'] + 1)

    df['contract_risk'] = df['Contract'].map({
        'Month-to-month': 2,
        'One year': 1,
        'Two year': 0
    })

    return df
