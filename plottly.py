import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

def f0(x, a, b):
    return a * x + b

def f1(x, a, b, c):
    return a * np.exp(b * x) + c

def f2(x, a, b, c):
    return a * x**2 + b * x + c

def f3(x, a, b):
    return a * np.log(x) + b

def f4(x, a, b):
    return a / x + b

def f5(x, a, b):
    return a / (x**2) + b

funcs = {
    '0': (f0, ['a', 'b']),
    '1': (f1, ['a', 'b', 'c']),
    '2': (f2, ['a', 'b', 'c']),
    '3': (f3, ['a', 'b']),
    '4': (f4, ['a', 'b']),
    '5': (f5, ['a', 'b']),
}

file_name = input('Place for files name: \n')
enter_xlabel = input('Enter x label: \n')
enter_ylabel = input('Enter y label: \n')
choice = input('0-linear, 1-exp, 2-square, 3-log, 4-1/x, 5-1/x^2: ').strip()

func, param_names = funcs[choice]
p0 = [float(input(f'Enter start point of parameter {name}: ')) for name in param_names]

df = pd.read_csv(file_name)
x = df.iloc[:, 0].to_numpy()
xerr = df.iloc[:, 1].to_numpy()
y = df.iloc[:, 2].to_numpy()
yerr = df.iloc[:, 3].to_numpy()

popt, pcov = curve_fit(func, x, y, p0=p0, sigma=yerr, absolute_sigma=True, maxfev=10000)
perr = np.sqrt(np.diag(pcov))

for name, val, err in zip(param_names, popt, perr):
    print(f"{name} = {val:.6g} +- {err:.6g}")

x_fit = np.linspace(x.min(), x.max(), 300)

plt.errorbar(x, y, xerr=xerr, yerr=yerr, fmt='o')
plt.plot(x_fit, func(x_fit, *popt))
plt.xlabel(enter_xlabel)
plt.ylabel(enter_ylabel)
plt.grid(True)
plt.show()
