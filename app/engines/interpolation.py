def interpolate(xk, xk1, p, k):
    return xk + ((xk1 - xk) * (p - k))