import numpy as np
def entropy_node(y):
    if len(y)==0:
        return 0.0
    p=np.unique(y,return_counts=True)[1]/len(y)
    return float(-np.sum(p*np.log2(p))+0.0)