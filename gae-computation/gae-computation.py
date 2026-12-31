def gae(rewards,values,gamma,lam):
    out=[0.0]*len(rewards)
    a=0.0
    for t in range(len(rewards)-1,-1,-1):
        a=rewards[t]+gamma*values[t+1]-values[t]+gamma*lam*a
        out[t]=float(a)
    return out