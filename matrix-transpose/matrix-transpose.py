import numpy as np
def matrix_transpose(A: list) -> np.ndarray:
    A=np.array(A)
    n,m=A.shape
    res=np.empty((m,n),dtype=A.dtype)
    for i in range(n):
        res[:,i]=A[i]
    return res