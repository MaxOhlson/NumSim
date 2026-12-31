import numpy as np
from scipy.optimize import fsolve

def eulerImplicit(f, tspan, u0, dt):
    timeVector = np.arange(tspan[0], tspan[1] + 1.e-14, dt)
    differentialVector = dt*np.ones_like(timeVector)
    if timeVector[-1] < tspan[1]:
        timeVector = np.append(timeVector, tspan[1])
        differentialVector = np.append(differentialVector, timeVector[-1] - timeVector[-2])
    solvedMatrix = np.zeros((len(timeVector), len(u0)))
    solvedMatrix[0,:] = u0
    for i in range(len(timeVector) -1):
        h = differentialVector[i]
        g = lambda y1: y1 - h*f(timeVector[i+1], y1) -solvedMatrix[i,:]
        y = fsolve(g, solvedMatrix[i, :])
        solvedMatrix[i+1, :] = y
    return timeVector, solvedMatrix