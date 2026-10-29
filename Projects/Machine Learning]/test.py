import numpy as np

numbers = np.array([5,10,15,20,25])

print(numbers * 3)

mean = 0
sum = 0
for i in numbers:
    sum = sum + i

mean = sum / len(numbers)
print("Mean:", mean)

max_value = numbers[0]
for num in numbers:
    if num > max_value:
        max_value = num

print("Maximum:", max_value)

for j in numbers:
    if j > 12:
        print(j)

a = np.array([2,4,6])
b = np.array([1,3,5])

print(a+b)
print(a*b)
print(np.sum(a))
print(np.dot(a,b))


print(a.shape)

matrix = np.array([
    [1,2,3],
    [4,5,6]
])

print(matrix.shape)

A = np.array([
    [1,2],
    [3,4]
])

B = np.array([
    [5,6],
    [7,8]
])

Result = A @ B
print(A.shape)
print(B.shape)
print(Result)
print(Result.shape)