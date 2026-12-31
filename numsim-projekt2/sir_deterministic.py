import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def sir(t, y, beta, gamma, N): # Determinstisk modell, given i projektbeskrivningen
  s, i, r = y
  result = np.array([-beta * i * s / N, beta * (i / N) * s - gamma * i, gamma * i])
  return result

# Tid 0 till 120
tspan = (0, 120)

# Parametrar
beta = 0.3
gamma = 1/7
N = 1000
infected = 5

# Startvärde
y0 = (N - infected, infected, 0)

# Plotta lösningen
sol = solve_ivp(sir, tspan, y0, args=(beta, gamma, N))
print(sol.y[2])
plt.plot(sol.t,sol.y[0],'r-')
plt.plot(sol.t,sol.y[1],'g-')
plt.plot(sol.t,sol.y[2],'b-')
plt.title('Uppgift 2')
plt.xlabel('tid, t')
plt.ylabel('Lösning')
plt.legend(["s(t)","i(t)", "i(r)"])
plt.show()