import numpy as np
def apply_homogeneous_transform(T,points):
    T=np.asarray(T,dtype=float)
    p=np.asarray(points,dtype=float)
    return p@T[:3,:3].T+T[:3,3]