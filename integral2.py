import numpy as np 

xInterval = (0, 2)
yInterval = (-1, 1)

N = 1000000

def f(x, y):
    return (x**2 + y**2) * np.exp(-x*y)

area = (xInterval[1] - xInterval[0]) * (yInterval[1] - yInterval[0])
resultVector = np.zeros(N)

for i in range (N):
    
    ux = np.random.uniform(xInterval[0], xInterval[1])
    uy = np.random.uniform(yInterval[0], yInterval[1])
    resultVector[i] = f(ux, uy)

mean = np.mean(resultVector)
I = area*mean
print(I)