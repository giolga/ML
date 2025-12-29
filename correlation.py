import math
from array import array

def mean(arr):
    return sum(arr) / len(arr)

x = [1,2,3,4,5]
y = [5,4,3,2,1]

mean_x = mean(x)
mean_y = mean(y)

def covariance(arr1, arr2):
    return sum((arr1[i] - mean_x) * (arr2[i] - mean_y) for i in range(len(x)))

def sigma(arr):
    return math.sqrt(sum( (arr[i] - mean_x) ** 2 for i in range(len(x)) ))

def correlation(arr1, arr2):
    return covariance(arr1, arr2) / (sigma(arr1) * sigma(arr2))

print(correlation(x, y))