import numpy as np
def value_iteration_step(values,transitions,rewards,gamma):
    q=np.asarray(rewards,dtype=float)+gamma*np.asarray(transitions,dtype=float)@np.asarray(values,dtype=float)
    return q.max(axis=1).tolist()