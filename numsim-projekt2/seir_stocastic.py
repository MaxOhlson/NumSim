import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from gillespie import SSA

# Parametrar
beta = 3/10
gamma = 1/7
alpha = 1/3
N = 1000
infected = 5

# Propensitetsvektorn:
def prop(X, coeff):
  s, e, i, r = X
  beta, gamma, alpha = coeff
  return np.array([beta * i * s/N,#1 S + I --> E + I
                    alpha*e,#2 E --> I
                      gamma*i ]) #3 I --> R

# Stökiometrivektron
def stoch():
  return np.array([[-1, 1, 0, 0], #1 S + I --> 2I
                   [0, -1, 1, 0], #2 E --> I
                   [0, 0, -1, 1]]) #3 I --> R

# Startvärden
X0 = np.array([N - infected, 0, infected, 0])

# Från tid 0 till 120
tspan = (0, 120)

sol = SSA(prop, stoch, X0, tspan, (beta, gamma, alpha))


s = np.array([])
e = np.array([])
i = np.array([])
r = np.array([])

# Separera lösningarna för grupperna
for j in range(len(sol[0])):
  s = np.append(s, sol[1][j][0])
  e = np.append(e, sol[1][j][1])
  i = np.append(i, sol[1][j][2])
  r = np.append(r, sol[1][j][3])
  
# Plotta
plt.plot(sol[0],s,'red')
plt.plot(sol[0],e,'purple')
plt.plot(sol[0],i,'green')
plt.plot(sol[0],r,'orange')
plt.title('Uppgift 1')
plt.xlabel('tid, t')
plt.ylabel('Lösning')
plt.legend(["s(t)", "e(t)", "i(t)", "r(t)"])
plt.show()