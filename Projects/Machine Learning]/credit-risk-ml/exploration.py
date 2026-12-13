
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



# Select columns containing numbers
numerical_features = X_train.select_dtypes(
    include=["number"]
).columns

# Select columns containing non-numerical data
categorical_features = X_train.select_dtypes(
    exclude=["number"]
).columns


print("Numerical features:")
print(numerical_features)

print("\nCategorical features:")
print(categorical_features)

print("Numerical Features:")
print(numerical_features)

print("\nCategorical features:")
print(categorical_features)

print("\n Number of numerical features:", len(numerical_features))
print("Number of categorical features:",len(categorical_features))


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


from sklearn.preprocessing import OneHotEncoder

# Create the encoder
encoder = OneHotEncoder(
    handle_unknown="ignore",
    sparse_output=False
)


housing_encoded = encoder.fit_transform(
    X_train[["housing"]]
)

categorical_encoder = OneHotEncoder(    #Creates an encoder object that will convert our categorical featuers into numerical featuers
    handle_unknown="ignore",
    sparse_output=False
)

X_train_encoded = categorical_encoder.fit_transform(
    X_train[categorical_features]
)

X_test_encoded = categorical_encoder.transform(
    X_test[categorical_features]
)

print("Encoded testing shape:",X_test_encoded)
print("Encoded training shape:" ,X_train_encoded.shape)
# Complete this

print("First five encoded observations:", X_train_encoded[:5])
# Complete this

print("Housing categories:")
print(encoder.categories_)

print("\nEncoded values:")
print(housing_encoded[:5])

print("\nEncoded shape:")
print(housing_encoded.shape)

print(categorical_encoder.get_feature_names_out())