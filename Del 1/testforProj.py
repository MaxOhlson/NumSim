import numpy as np
import scipy.constants as sc
import matplotlib.pyplot as plt

def ode_rhs(t, y, *args):
    return np.exp(t)

def symplectic_euler(f, tspan, x0, u0, dt, *args):
    timeVector = np.arange(tspan[0], tspan[1], dt) #Definierar en tidsvek
    differentialVector = dt * np.ones_like(timeVector) #Definierar en steglängdsvektor

    if differentialVector[-1] < tspan[1]: #Tar hand om ett edge case då tspan[1] inte är med i timeVector
        timeVector = np.append(timeVector, tspan[1])
        differentialVector = np.append(differentialVector, timeVector[-1] -  timeVector[-2])

    x = np.zeros((len(timeVector), len(x0))) #position
    x[0, : ] = x0   #Begynnelsevärdet

    u = np.zeros((len(timeVector), len(u0))) #hastighet
    u[0, : ] = u0   #Begynnelsevärdet
    
    for i in range(len(timeVector) - 1): # Går igenom tidspannet och räknar respektive u och x
        h = differentialVector[i]
        u[i + 1, : ] = u[i] + h * f(timeVector[i],  x[i, : ], *args)
        x[i + 1, : ] = x[i] + h * u[i + 1, : ]
        
    return timeVector, u, x #Returnerar timeVector, velocity, and position

tspan = (0, 10)
dt = 0.1
x0 = np.array([0])
u0 = np.array([0])
sol = symplectic_euler(ode_rhs, tspan, x0, u0, dt)
print(sol[1])
print(sol[2])

plt.plot(sol[0], sol[1])
plt.xlabel("t")
plt.ylabel("y(t)")
plt.show()