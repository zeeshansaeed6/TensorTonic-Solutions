import math
def gaussian_kernel(size,sigma):
    c=size//2
    k=[[math.exp(-((i-c)**2+(j-c)**2)/(2*sigma**2)) for j in range(size)] for i in range(size)]
    s=sum(map(sum,k))
    return [[v/s for v in row] for row in k]