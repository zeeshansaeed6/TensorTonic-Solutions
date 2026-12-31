import numpy as np
def sample_var_std(x):
    v=float(np.var(x,ddof=1))
    return {'variance':v,'standard_deviation':float(np.sqrt(v))}