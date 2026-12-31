import numpy as np
def adam_step(param,grad,m,v,t,lr=1e-3,beta1=0.9,beta2=0.999,eps=1e-8):
    p,g,m,v=(np.asarray(a,dtype=float) for a in (param,grad,m,v))
    m=beta1*m+(1-beta1)*g
    v=beta2*v+(1-beta2)*g**2
    p=p-lr*(m/(1-beta1**t))/(np.sqrt(v/(1-beta2**t))+eps)
    return p,m,v