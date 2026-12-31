def precision_recall_at_k(recommended,relevant,k):
    r=set(relevant)
    h=len(set(recommended[:k])&r)
    return [h/k,h/len(r) if r else 0.0]