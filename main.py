import os
from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
o=[]
for _ in range(next(a)):
 t=[]
 for _ in range(next(a)):
  x=next(a);j=bisect_left(t,x);t[j:j+1]=x,
 o+=len(t),
open('/output/'+f[:-3]+'.out','w').write('\n'.join(map(str,o)))
