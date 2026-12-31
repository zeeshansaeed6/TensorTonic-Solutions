import numpy as np
def go_group_liberties(board,row,col):
    n=len(board)
    c=board[row][col]
    group={(row,col)}
    libs=set()
    stack=[(row,col)]
    while stack:
        r,k=stack.pop()
        for p,q in ((r+1,k),(r-1,k),(r,k+1),(r,k-1)):
            if 0<=p<n and 0<=q<n:
                if board[p][q]==0:
                    libs.add((p,q))
                elif board[p][q]==c and (p,q) not in group:
                    group.add((p,q))
                    stack.append((p,q))
    return sorted(map(list,group)),sorted(map(list,libs))