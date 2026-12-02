import math, time, sys
from functools import lru_cache
t0=time.time()
def amod(m, N):
    # Independent Heinz-recurrence mod m; truncate at j where m | (j-1)! (Kempner).
    L=1; f=1
    while f % m: L+=1; f*=L
    L=max(L,1)
    reach={1}; st=[1]
    while st:
        g=st.pop()
        for j in range(1,L+1):
            h=math.lcm(g,j)
            if h not in reach: reach.add(h); st.append(h)
    gs=sorted(reach); ix={g:i for i,g in enumerate(gs)}
    tr=[[ix[math.lcm(g,j)] for j in range(L+1) if j>0] for g in gs]
    dp=[[g%m for g in gs]]
    for n in range(1,N+1):
        lim=min(n,L); ff=[1]
        for j in range(2,lim+1): ff.append(ff[-1]*(n-j+1)%m)
        row=[]
        for i in range(len(gs)):
            t=tr[i]; s=0
            for j in range(1,lim+1): s+=ff[j-1]*dp[n-j][t[j-1]]
            row.append(s%m)
        dp.append(row)
    return [r[0] for r in dp]
# exact cross-check small n
@lru_cache(None)
def b(n,g):
    return g if n==0 else sum(math.perm(n-1,j-1)*b(n-j,math.lcm(g,j)) for j in range(1,n+1))
ex=[b(n,1) for n in range(40)]
for m in (8,9,16,27,32,64,81,125):
    s=amod(m,39); assert all(s[n]==ex[n]%m for n in range(40)),m
print("cross-check exact vs mod OK")
def N0(p,e): return 0 if e==1 else p*(2*e-3)
def exact_minimal(m,p,e):
    # Rigorous GIVEN the theorem: seq is P0-periodic from N0, so a window N0+2*P0 decides everything.
    n0=N0(p,e); P0=1 if m==2 else m
    s=amod(m,n0+2*P0+2)
    for n in range(n0,n0+P0+1): assert s[n+P0]==s[n]
    # minimal period: smallest divisor P of P0 with s[n+P]==s[n] on [n0, n0+P0)
    Pm=min(P for P in range(1,P0+1) if P0%P==0 and all(s[n+P]==s[n] for n in range(n0,n0+P0)))
    Nm=0
    for n in range(n0-1,-1,-1):
        if s[n+Pm]!=s[n]: Nm=n+1;break
    return Nm,Pm,n0,P0
for (p,es) in [(2,range(1,11)),(3,range(1,7)),(5,range(1,4)),(7,range(1,3)),(11,[1,2]),(13,[1,2])]:
    for e in es:
        if time.time()-t0>45: print("time cap"); sys.exit()
        Nm,Pm,n0,P0=exact_minimal(p**e,p,e)
        print(f"{p}^{e}={p**e}: Nmin={Nm} N0={n0} Pmin={Pm} P0={P0}",flush=True)
# 2-adic valuation of a(n+2^e)-a(n): does it equal 1+ceil(floor(n/2)/2) below e?
K=16; M=2**K; s=amod(M, 2**7+30)
def v2(x):
    x%=M
    if x==0: return f">={K}"
    c=0
    while x%2==0: x//=2;c+=1
    return c
for e in range(2,8):
    print(e,[v2(s[n+2**e]-s[n]) for n in range(0,4*e-4)], "bound",[1+math.ceil((n//2)/2) for n in range(0,4*e-4)])
print("elapsed %.1fs"%(time.time()-t0))
