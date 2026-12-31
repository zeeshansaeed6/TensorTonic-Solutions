import numpy as np
def positional_encoding(seq_len,d_model,base=10000.0):
    pos=np.arange(seq_len)[:,None]
    i=np.arange(d_model)
    a=pos/base**(2*(i//2)/d_model)
    out=np.empty((seq_len,d_model),dtype=float)
    out[:,0::2]=np.sin(a[:,0::2])
    out[:,1::2]=np.cos(a[:,1::2])
    return out