import os
from math import gcd
S=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47)
def P(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in S[:12]:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def R(n):
 y=2;c=1
 while 1:
  g=r=1;x=ys=y
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    ys=y;q=1
    for _ in range(min(32,r-k)):
     y=(y*y+c)%n;q*=x-y
    g=gcd(q%n,n);k+=32
   r*=2
  if g==n:
   g=1
   while g<2:ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g<n:return g
  c+=1;y=c+1
def F(n):
 if n<2:return
 for p in S:
  if n%p<1:L.append(p);F(n//p);return
 if P(n):L.append(n);return
 d=R(n);F(d);F(n//d)
def G(x):
 global L;L=[];F(x);t=1
 for p in set(L):t*=(p**(L.count(p)+1)-1)//(p-1)
 return t
f,=os.listdir('/input')
a=list(map(int,open('/input/'+f,'rb').read().split()))
open('/output/'+f[:-3]+'.out','w').write('\n'.join(map(str,map(G,a[1:])))+'\n')
