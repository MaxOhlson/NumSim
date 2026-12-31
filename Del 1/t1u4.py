import numpy as np
from scipy.optimize import fsolve
import matplotlib.pyplot as plt

def ode_rhs (t, y):
    return np.exp(t * np.sin(y))

dt = 0.1
tstart = 0
tend = 3
tspan1 = (tstart, tend)
init = np.array([0])

def trapets(f, yInit, h, tspan):
    timeVector = np.arange(tspan[0], tspan[1], h)
    differentialVector = h*np.ones_like(timeVector)
    solutionMatrix = np.zeros((len(timeVector), len(yInit)))
    solutionMatrix[0,:] = yInit
    for i in range (len(timeVector) -1):
        he = differentialVector[i]
        ti = timeVector[i]
        tiplusone = timeVector[i+1]
        yi = solutionMatrix[i]
        g = lambda y1 : y1 - yi -0.5*h*(f(ti, yi) +f(tiplusone, y1))
        yiplusone = fsolve(g, yi)
        solutionMatrix[i+1] = yiplusone[0]
    return timeVector, solutionMatrix

sol = trapets(ode_rhs, init, dt, tspan1)

plt.plot(sol[0], sol[1])
plt.xlabel("t")
plt.ylabel("y(t) via trapets")
plt.show()