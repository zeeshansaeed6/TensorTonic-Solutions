import numpy as np
def dropout(x,p=0.5,rng=None):
    x=np.asarray(x,dtype=float)
    r=rng.random(x.shape) if rng is not None else np.random.random(x.shape)
    m=(r>=p)/(1-p)
    return x*m,m