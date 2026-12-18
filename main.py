from math import gcd,isqrt
import os
B=range(2,38)
def P(n):
 for p in B:
  if n%p<1:return n==p
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in B:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def R(n):
 if n%2<1:return 2
 c=1
 while 1:
  y=2;g=r=q=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    z=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g<2:
    z=(z*z+c)%n;g=gcd(x-z,n)
  if g<n:return g
  c+=1
def F(n,o):
 if n<2:return
 if P(n):o.append(n);return
 r=isqrt(n)
 if r*r==n:F(r,o);F(r,o);return
 d=R(n);F(d,o);F(n//d,o)
def S(n):
 o=[];F(n,o);r=1
 for p in set(o):r*=(p**(o.count(p)+1)-1)//(p-1)
 return r
f=os.listdir("/input")[0]
os.makedirs("/output",exist_ok=1)
open("/output/"+f[:-3]+".out","w").write("\n".join(map(str,map(S,map(int,open("/input/"+f).read().split()[1:]))))+"\n")
