import os
from math import gcd,isqrt,prod
S=2,3,5,7,11,13,17,19,23,29,31,37
def p(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 return all(pow(a,d,n)==1 or any(pow(a,d<<i,n)==n-1 for i in range(s)) for a in S)
def r(n,c=1,g=gcd):
 y=2;d=k=1
 while d<2:
  x=y
  for _ in range(k):
   y=y*y%n+c;d=g(x-y,n)
   if d>1:break
  k*=2
 return d if d<n else r(n,c+1)
def f(n):
 if n<2:return[]
 for q in S:
  if n%q<1:return[q]+f(n//q)
 s=isqrt(n)
 return f(s)*2 if s*s==n else[n]if p(n)else f(d:=r(n))+f(n//d)
def g(n):
 L=f(n)
 return prod((q**(L.count(q)+1)-1)//(q-1)for q in set(L))
i,=os.listdir('/input')
*a,=map(int,open('/input/'+i).read().split())
print(*map(g,a[1:]),sep='\n',file=open('/output/'+i[:-2]+'out','w'))
