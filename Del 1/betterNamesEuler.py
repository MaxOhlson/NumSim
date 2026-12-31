import numpy as np 
from scipy.optimize import fsolve

def euler(f, tspan, u0, dt, *args):
    vectorOfTimes = np.arange(tspan[0], tspan[1] + 1.e-14, dt)
    vectorOfDifferentials = dt*np.ones_like(vectorOfTimes)
    
    if vectorOfTimes[-1] < tspan[1]:
        vectorOfTimes = np.append(vectorOfTimes, tspan[1])
        vectorOfDifferentials = np.append(vectorOfDifferentials, vectorOfTimes[-1] - vectorOfTimes[-2])
    
    solvedMatrix = np.zeros((len(vectorOfTimes), len(u0)))
    solvedMatrix[0,:] = u0
    
    for i in range(len(vectorOfTimes) - 1 ):
        eulExpr = f(vectorOfTimes[i], solvedMatrix[i,:], *args)
        solvedMatrix[i+1, :] = solvedMatrix[i, :] + vectorOfDifferentials[i]*eulExpr
        
    return vectorOfTimes, solvedMatrix
