import numpy as np
from scipy.optimize import fsolve
import matplotlib.pyplot as plt

# Trapets
def trapets(f, tspan, u0, dt):
    timeVector = np.arange(tspan[0],tspan[1]+1.e-14,dt)
    differential_vector = dt*np.ones_like(timeVector)
    if timeVector[-1] < tspan[1]:
        timeVector = np.append(timeVector,tspan[1])
        differential_vector = np.append(differential_vector, timeVector[-1]-timeVector[-2])   
   
    solvedMatrix = np.zeros(len(timeVector))
    solvedMatrix[0] = u0
    for i in range(len(timeVector)-1):
        h = differential_vector[i]
        g = lambda y1: y1 - 0.5*h*f(timeVector[i+1], y1) - solvedMatrix[i] - 0.5*h*f(timeVector[i],solvedMatrix[i])
        solvedMatrix[i+1] = fsolve(g,solvedMatrix[i])[0] 
    return timeVector, solvedMatrix

def ODE_func(t,y):
    #p = 10*t*np.sin(y)
    #yprim = np.exp(p)
    return np.exp(y)

tspan = (0,3)
y0 = 0
dt = 0.1
t, y = trapets(ODE_func, tspan, y0, dt)

plt.plot(t,y)
plt.xlabel("t")
plt.ylabel("y")
plt.show()
