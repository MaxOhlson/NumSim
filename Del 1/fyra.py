import numpy as np
from scipy.optimize import fsolve
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

def somef(t, u):
    return np.sin(u) + t

def trapez(f, tstart, tfinish, h, y0):
    timeVector = np.arange(tstart, tfinish, h)
    differentialVector = h*np.ones_like(timeVector)
    solutionMatrix = np.zeros(len(timeVector))
    
    for i in range (len(timeVector) -1):
        t = timeVector[i]
        d = differentialVector[i]
        t1 = timeVector[i +1]
        y = solutionMatrix[i]
        g = lambda y1 : y1 - y -0.5*d*f(t, y) -0.5*d*f(y1, t1) 
        u = fsolve(g, y0)
        solutionMatrix[i+1] = u[0]
    
    return timeVector, solutionMatrix

initalValue = np.array([0])
start = 0
finish = 30

ans = trapez(somef, start, finish, 0.1, initalValue)

plt.plot(ans[0], ans[1])
plt.xlabel("t")
plt.ylabel("y")
plt.show()