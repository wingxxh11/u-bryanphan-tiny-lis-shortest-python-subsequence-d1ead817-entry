import os
from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
o=''
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):
  j=bisect_left(t,x:=next(a));t[j:j+1]=x,
 o+=str(len(t))+'\n'
open('/output/'+f[:-2]+'out','w').write(o)
