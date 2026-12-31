# Eulers metod implementerad i en funktion. Fungerar även för system av ODEer, och
# med möjlighet att överföra eventuella extra-parametrar hos ODE'n.
import numpy as np
def euler(f, tspan, u0, dt, *args):
    # Skapa vektor med tidpunker samt vektor med steglängder. Om tidpunkterna inte
    # "når fram" till sluttiden (vilket händer om intervallets längd inte är jämnt
    # delbart med dt) så adderas slutpunkten sist i t_vec. Tidsteget dt kommer då
    # att bli kortare i sista intervallet. Tidstegen lagras i en vektor, dt_vec.
    t_vec = np.arange(tspan[0],tspan[1]+1.e-14,dt)
    dt_vec = dt*np.ones_like(t_vec)
    if t_vec[-1] < tspan[1]:
        t_vec = np.append(t_vec,tspan[1])
        dt_vec = np.append(dt_vec, t_vec[-1]-t_vec[-2])
    u = np.zeros((len(t_vec),len(u0))) # Fördefiniera lösningsmatris med nollor
    u[0,:] = u0 # Placera begynnelsevärdet först
    for i in range(len(t_vec)-1):
        k = f(t_vec[i],u[i,:],*args)
        u[i+1,:] = u[i,:]+dt_vec[i]*k
    return t_vec, u
