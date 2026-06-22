import sys
import time
import pandas
import numpy as np
from sklearn import linear_model
from sklearn.preprocessing import PolynomialFeatures
import matplotlib.pyplot as plt

inputfile='mittaus.csv'


data=pandas.read_csv(inputfile)

x = data['x'].values
y = data['y'].values

kerroin = np.polyfit(x, y, 2)

nk = np.roots(kerroin)

tulos = max(nk)

print ("Tulos pyoristettyna:")
print(f"{tulos:.2f}")
print ("Tarkka tulos:")
print(tulos)

# x = cldata['T'].values.reshape(-1, 1)
# y = cldata['E'].values

