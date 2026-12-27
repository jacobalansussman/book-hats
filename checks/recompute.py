from math import prod, comb, isqrt
from fractions import Fraction as Q
from bisect import bisect_right
from functools import cache
from itertools import product
def M(k): return 1+sum(j**j for j in range(1,k+1))
@cache
def closed(d):
    V=[1]
    L=[d]
    while V[-1]<=1000000:
        b=1+(len(V)-1)//d
        for j in range(1,d+1):
            vol=b**(d-j)*(b+1)**j
            V.append(vol)
            L.append((d-j)*(vol//b)+j*(vol//(b+1)))
    return V,L
@cache
def F(d,t):
    if t==0:return 0
    if d==1:return 1
    if d==2:return isqrt(4*t-1)+1
    V,L=closed(d)
    idx=bisect_right(V,t)-1
    return L[idx]+F(d-1,t-V[idx])
def profiles(n,s,L):
    if n==0:yield ();return
    for c in L:
        if c>min(s,n):break
        for p in profiles(n-c,c,L):yield (c,)+p
for k in (3,4,5,6):
    T=M(k-1)
    K=k**k
    V=K//k
    D=T+k*k-2*k
    B=(K+D)//(k+1)
    U=T
    for m in range(K+T,K+D+1):
        ok=[i for i in range(T,m if k<5 else B+1) if F(k-1,i)+F(k,m-i)<m]
        if k>=5:
            U=max(U,*ok) if ok else U
            continue
        counts=[]
        for p in profiles(m,m,ok):
            cap=m-1-sum(F(k-1,i) for i in p)
            if max(p)>cap:continue
            counts.append(sum(len(p)*i>(len(p)-1)*cap for i in p))
        print(k,m-K-T,len(counts),min(counts))
    if k>=5:
        J=V+D-T-((T+1)//2)
        def peak(x): return max(i-F(k-1,i) for i in range(x+1))
        print(k,T,D,B,U,J,peak(U),peak(J),2*peak(U)+peak(J),V//k)
for k in [7,8]:
    V=k**(k-1)
    d=k-1
    A=d**d
    j=0
    B=lambda x:k**x*d**(d-x)
    for t in range(0,V+1):
        while j+1<d and t>B(j+1):j+=1
        h=k*(t-F(d,t))
        Gscaled=(d*k*(B(j)-F(d,B(j)))+(k+j)*(t-B(j))) if t>=A else 0
        assert h*d<=Gscaled
    print('all integral polygon bounds through',V,'for k',k)
figure=[(x,y,z) for x,y,z in product([1,2,3,9],[4,5,6],[7,8,9]) if len({x,y,z})==3]
print('Figure 1',len(figure),len(set().union(*figure)),[len({a[:i]+a[i+1:] for a in figure}) for i in range(3)])
for n,q in [(6,9),(7,10),(8,11),(9,11)]:
    m=q-2
    u=n//2
    values={}
    for profile in profiles(n,n,range(1,n+1)):
        if len(profile)>m:continue
        r=profile+(0,)*(m-len(profile))
        ways=sum(comb(n-x-y,u-y) for i,x in enumerate(r) for j,y in enumerate(r) if i!=j and 0<=u-y<=n-x-y)
        values[profile]=Q(ways,comb(n,u))
    print('pages',n,'colors',q,'profiles',len(values),'minimum',min(values.values()),'capacity',2*m,'minimizers',[p for p,v in values.items() if v==min(values.values())])
