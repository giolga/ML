import pandas as pd
import numpy as np

df = pd.read_csv('C:\\Users\\GioLGA\\PycharmProjects\\cda01\\network_data.csv')
x = df.iloc[:, 0].values
y = df.iloc[:, 1].values

print(x)
print(y)
