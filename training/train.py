import pickle

import numpy as np
import pandas as pd
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier

def load_data():
    df = pd.read_csv('data/Churn_Modelling.csv')
    return df.drop(columns=['RowNumber', 'CustomerId', 'Surname'])

def encode_data(df):
    encoders = {}
    for column in df.select_dtypes(exclude='number').columns:
        le = LabelEncoder()
        df[column] = le.fit_transform(df[column])
        encoders[column] = le

    with open('encoder.pkl', 'wb') as f:
        pickle.dump(encoders, f)
    return df

def build_xgboost():
    return XGBClassifier(n_estimators=300, max_depth=4,
                         learning_rate=0.03, random_state=42)

def compare_models(X_train, y_train):
    models = {
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'Random Forest': RandomForestClassifier(random_state=42),
        'XGBoost': build_xgboost(),
    }
    for name, model in models.items():
        pipeline = make_pipeline(SMOTE(random_state=42), model)
        scores = cross_val_score(pipeline, X_train, y_train, cv=5, scoring='f1')
        print(f'{name} cross validation F1: {np.mean(scores):.2f}')

def predict_sample():
    with open('customer_churn_model.pkl', 'rb') as f:
        model = pickle.load(f)['model_name']
    with open('encoder.pkl', 'rb') as f:
        encoders = pickle.load(f)

    input_data = pd.DataFrame([{
        'CreditScore': 619, 'Geography': 'France', 'Gender': 'Female',
        'Age': 42, 'Tenure': 2, 'Balance': 0.0, 'NumOfProducts': 1,
        'HasCrCard': 1, 'IsActiveMember': 1, 'EstimatedSalary': 101348.88,
    }])
    for column, encoder in encoders.items():
        input_data[column] = encoder.transform(input_data[column])

    prediction = model.predict(input_data)[0]
    print(f"Prediction: {'Exited' if prediction == 1 else 'Not Exited'}")
    print(f'Prediction probability: {model.predict_proba(input_data)}')

def main():
    df = encode_data(load_data())
    X = df.drop(columns='Exited')
    y = df['Exited']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    compare_models(X_train, y_train)

    X_smote, y_smote = SMOTE(random_state=42).fit_resample(X_train, y_train)
    model = build_xgboost()
    model.fit(X_smote, y_smote)

    y_pred = model.predict(X_test)
    print('Accuracy:', accuracy_score(y_test, y_pred))
    print('Confusion matrix:\n', confusion_matrix(y_test, y_pred))
    print('Classification report:\n', classification_report(y_test, y_pred))

    with open('customer_churn_model.pkl', 'wb') as f:
        pickle.dump({'model_name': model, 'features_name': X.columns.tolist()}, f)

    predict_sample()


if __name__ == '__main__':
    main()
