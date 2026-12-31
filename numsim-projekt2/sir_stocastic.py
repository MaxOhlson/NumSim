from matplotlib import pyplot as plt
from gillespie import SSA
import numpy as np

# Parametrar
beta = 3/10
gamma = 1/7
N = 1000
infected = 5

# Propensitetsvektor
def prop(X, coeff):
  s, i, r = X
  beta, gamma = coeff
  return np.array([beta * i * s/N, #1 S + I --> 2I
                    gamma * i]) #2 I --> R

# Stökiometrivektor
def stoch():
  return np.array([[-1, 1, 0], #1 S + I --> 2I
                   [0, -1, 1]]) #2 I --> R

# Startvärde
X0 = np.array([N - infected, infected, 0])

# Från tid 0 till 120
tspan = (0, 120)

sol = SSA(prop, stoch, X0, tspan, (beta, gamma))


s = np.array([])
i = np.array([])
r = np.array([])

# Separera lösningarna för grupperna
for j in range(len(sol[0])):
  s = np.append(s, sol[1][j][0])
  i = np.append(i, sol[1][j][1])
  r = np.append(r, sol[1][j][2])
  

# Plotta lösningarna
plt.plot(sol[0],s,'red')
plt.plot(sol[0],i,'green')
plt.plot(sol[0],r,'orange')
plt.title('Uppgift 1')
plt.xlabel('tid, t')
plt.ylabel('Lösning')
plt.legend(["s(t)","i(t)", "r(t)"])
plt.show()