import numpy as np

xInterval = (-2, 2)
yInterval = (-1, 1)

N = 10000

def f (x, y):
    return x*np.exp(-1 * x**2 -y**2)

f_values = np.zeros(N)
for i in range (N):
    ux = np.random.uniform(xInterval[0], xInterval[1])
    uy = np.random.uniform(yInterval[0], yInterval[1])
    f_values[i] = f(ux, uy)

area = (xInterval[1] - xInterval[0]) * (yInterval[1] - yInterval[0])
mean = np.mean(f_values)
I = area * mean
print(I)