import numpy as np
import scipy as sp
import pandas as pd

def f1(x):
    return x*x

file_name = input('Place for files name')

x = np.array(pd.read_csv(file_name, usecols=[1]))
y = np.array(pd.read_csv(file_name, usecols=[3]))
h = 0.01


n = np.size(x)

m = np.zeros(n)

m[0][0] = 1.0
m[n-1][n-1] = 1.0

eqm = np.zeros(n)

eqm[0] = 0.0
eqm[n-1] = 0.0

beta = m[0][0]
rho = m[0]

for i in n:
    m[i][i] = 4.0*h
    m[i][i-1] = h
    m[i][i+1] = h
    eqm[i] = 6.0/h*(y[i+1]- 2*y[i]+ y[i-1])

    beta[i] = m[i][i] - (m[i][i-1]/beta[i-1])* m[i-1][i]
    rho[i] = eqm[i] - m[i][i-1]/beta[i-1]*rho(i-1)

pb = np.array(n)

pb[n-1] = rho[n-1]/beta[n-1]

    




