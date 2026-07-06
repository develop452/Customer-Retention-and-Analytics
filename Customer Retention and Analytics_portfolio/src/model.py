
from sklearn.ensemble import RandomForestClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier

def train_model(X_train, y_train):
    rf = RandomForestClassifier()
    rf.fit(X_train, y_train)

    xgb = XGBClassifier(eval_metric='logloss')
    lgb = LGBMClassifier()

    stack_model = StackingClassifier(
        estimators=[
            ('rf', rf),
            ('xgb', xgb),
            ('lgb', lgb)
        ],
        final_estimator=LogisticRegression()
    )

    stack_model.fit(X_train, y_train)
    return stack_model
