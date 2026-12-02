X,N,s=int(input()),int(input()),0
for _ in range(N):
    p,n=map(int,input().split())
    s+=p*n
print("Yes" if s == X else "No")