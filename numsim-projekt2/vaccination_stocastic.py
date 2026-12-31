import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from gillespie import SSA

# Parametrar
beta = 3/10
gamma = 1/7
alpha = 1/3
micro = 1/30  # This parameter is the time it takes for the sick to become dead,
              # a value close to 0 would indicate that they would die very slowly
              # and become resistant instead of dying. But a value greater than 0 
              # would make the sick patients die very quick and not be able to become resistant
v_rate = 1
N = 1000
infected = 5

# Propensitetsvektor:
def prop(X, coeff):
  s, e, i, r, d, v = X
  beta, alpha, gamma, micro, v_rate = coeff
  if (s <= 0):
    v_rate = 0
  return np.array([beta * i * s/N, #1 S + I --> E + I
                    alpha*e,#2 E --> I
                    gamma * i, #3 I --> R
                    micro * i, #4 I --> D
                    v_rate]) #5 S --> V

# Stökiometrivektorn:
def stoch():
  return np.array([[-1, 1, 0, 0, 0, 0],#1 S + I --> E + I
                   [0, -1, 1, 0, 0, 0], #2 E --> I
                   [0, 0, -1, 1, 0, 0], #3 I --> R
                   [0, 0, -1, 0, 1, 0], #4 I --> D
                   [-1, 0, 0, 0, 0, 1]]) #5 S --> V

# Starvärden
X0 = np.array([N - infected, 0, infected, 0, 0, 0])
# Från tid 0 till 120
tspan = (0, 120)

sol = SSA(prop, stoch, X0, tspan, (beta, alpha, gamma, micro, v_rate))


s = np.array([])
e = np.array([])
i = np.array([])
r = np.array([])
d = np.array([])
v = np.array([])

# Separera lösningarna för grupperna
for j in range(len(sol[0])):
  s = np.append(s, sol[1][j][0])
  e = np.append(e, sol[1][j][1])
  i = np.append(i, sol[1][j][2])
  r = np.append(r, sol[1][j][3])
  d = np.append(d, sol[1][j][4])
  v = np.append(v, sol[1][j][5])
  
# Plotta
plt.plot(sol[0],s,'red')
plt.plot(sol[0],e,'purple')
plt.plot(sol[0],i,'green')
plt.plot(sol[0],r,'orange')
plt.plot(sol[0],d,'black')
plt.plot(sol[0],v,'yellow')


plt.title('Vaccination model')
plt.xlabel('tid, t')
plt.ylabel('Lösning')
plt.legend(["s(t)", "e(t)", "i(t)", "r(t)", "d(t)", "v(t)"])
plt.show()