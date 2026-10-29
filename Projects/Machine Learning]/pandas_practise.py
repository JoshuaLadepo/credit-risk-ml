
import pandas as pd

data = {
    "age": [21, 35, None, 28, 50],
    "income": [25000, None, 60000, 32000, 75000],
    "loan_default": [0, 0, 1, 0, 1]
}

df = pd.DataFrame(data)

print(df)
print(df.shape)
print(df.head())
income = df["income"]
age = df["age"]
loan_default = df["loan_default"]
mean = 0 
sum = 0
for i in income:
    sum = sum + i
mean = sum / len(income)
print(mean)


print(df[df["age"]>30])
count = 0
for j in loan_default:
    if j == 1:
        count += 1
print(count)

rows,columns = df.shape
print("Rows:",rows)
print("columns:",columns)

missing_age = age.isnull().sum()
missing_income = income.isnull().sum()

print(missing_age)
print(missing_income)

average_age = age.mean()
median_income = income.median()




