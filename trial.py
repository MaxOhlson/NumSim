ivmport numpy as np

nr = 1000
radius = 5

def randomPOD(R):
    theta = np.random.uniform(-np.pi, np.pi)
    
    x = ri * np.cos(theta)
    y = ri * np.sin(theta)
    return (x, y)

def randomPointsOnDisc(R, n):
    result = np.zeros(n, dtype = object)
    for i in range(n):
        t = randomPOD(R)
        result[i] = t



val = randomPointsOnDisc(radius, nr)