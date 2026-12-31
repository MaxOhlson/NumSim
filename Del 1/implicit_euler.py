# Implicit Euler (Euler bakåt)
import numpy as np
from scipy.optimize import fsolve
# Implicit Euler (fungerar även för system av ODEer)
def implicit_Euler(f, tspan, u0, dt):
    t_vec = np.arange(tspan[0],tspan[1]+1.e-14,dt)
    dt_vec = dt*np.ones_like(t_vec)
    if t_vec[-1] < tspan[1]:
        t_vec = np.append(t_vec,tspan[1])
        dt_vec = np.append(dt_vec, t_vec[-1]-t_vec[-2])
    u = np.zeros((len(t_vec),len(u0)))
    u[0,:]= u0
    for i in range(len(t_vec)-1):
        h = dt_vec[i]
        g = lambda y1: y1 - h*f(t_vec[i+1]+ h, y1) - u[i,:]
        y = fsolve(g,u[i,:])
        u[i+1,:] = y
    return t_vec, u
