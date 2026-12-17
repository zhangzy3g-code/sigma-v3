from math import gcd,prod,isqrt
import os
P=[2,3,5,7,11,13,17,19,23,29,31,37]
def pr(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 return all(pow(a,d,n)in(1,n-1)or any(pow(a,d<<i,n)==n-1 for i in range(1,s))for a in P if a<n)
def rh(n):
 if n%2<1:return 2
 for c in range(1,99):
  x=y=2;r=k=8;g=1
  while g<2:
   ys=y;q=1
   for i in range(8):
    y=(y*y+c)%n;q*=x-y
   g=gcd(q,n);k+=8
   if k>=r and g<2:x=y;r*=2;k=0
  if g<n:return g
  g=1
  while g<2:
   ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g<n:return g
def fa(n,o):
 r=isqrt(n)
 if r*r==n:fa(r,o);fa(r,o)
 elif pr(n):o[n]=o.get(n,0)+1
 else:p=rh(n);fa(p,o);fa(n//p,o)
def sg(n):
 o={};fa(n,o)
 return prod((p**(e+1)-1)//(p-1)for p,e in o.items())
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split()[1:])
open('/output/'+f[:-3]+'.out','w').write('\n'.join(map(str,map(sg,a))))
