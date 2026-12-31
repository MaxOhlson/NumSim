import numpy as np
int_x = [0, 1]
int_y = [-1, 1]
N = 10000000
fxy = np.zeros(N)
for i in range (N):
    ux = np.random.uniform(int_x[0], int_x[1], size = 1)
    uy = np.random.uniform(int_y[0], int_y[1], size = 1)
    fxy[i] = (uy**2) * np.exp(ux)
area = (int_x[1] - int_x[0]) * (int_y[1] - int_y[0])
I = area * np.mean(fxy)
print(I)
