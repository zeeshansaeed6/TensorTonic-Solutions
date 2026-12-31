import numpy as np
def bootstrap_mean(x,n_bootstrap=1000,ci=0.95,seed=0):
    x=np.asarray(x,dtype=float)
    rng=np.random.default_rng(seed)
    means=x[rng.integers(0,len(x),size=(n_bootstrap,len(x)))].mean(axis=1)
    a=(1-ci)/2
    lo,hi=np.quantile(means,[a,1-a])
    return {'bootstrap_mean':float(means.mean()),'lower':float(lo),'upper':float(hi)}