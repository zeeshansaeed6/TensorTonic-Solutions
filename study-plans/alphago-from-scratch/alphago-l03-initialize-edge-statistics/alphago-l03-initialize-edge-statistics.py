import numpy as np
def initialize_mcts_edges(policy_logits,legal_mask):
    n=len(policy_logits)
    logits=np.asarray(policy_logits,dtype=np.float64)
    mask=np.asarray(legal_mask,dtype=bool)
    p=np.zeros(n)
    e=np.exp(logits[mask]-logits[mask].max())
    p[mask]=e/e.sum()
    return {'N':np.zeros(n,dtype=np.int64),'W':np.zeros(n),'Q':np.zeros(n),'P':p}