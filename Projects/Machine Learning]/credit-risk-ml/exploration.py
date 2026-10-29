
import pandas as pd
import numpy as np
from sklearn.datasets import fetch_openml

# Load the German Credit dataset
dataset = fetch_openml(
    data_id=31,
    as_frame=True
)

# Separate features and target
X = dataset.data
y = dataset.target


from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)

print("Training labels:", y_train.shape)
print("Testing labels:", y_test.shape)


print("First five rows:")
print(X.head())

print("\nDataset shape:")
print(X.shape)

print("\nTarget distribution:")
print(y.value_counts())

print("columns names")
print(X.columns)

print("Number of columns")
print(X.shape[1])

print("Missing values")
print(X.isnull().sum())

print(X.dtypes)