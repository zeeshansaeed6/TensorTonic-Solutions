def gradient_descent_quadratic(a,b,c,x0,lr,steps):
    x=float(x0)
    for _ in range(steps):
        x-=lr*(2*a*x+b)
    return float(x)