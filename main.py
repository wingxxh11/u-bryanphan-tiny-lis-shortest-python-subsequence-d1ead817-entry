import os,bisect
q=os.listdir('/input')[0]
a=map(int,open('/input/'+q).read().split())
o=''
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):
  j=bisect.bisect_left(t,x:=next(a));t[j:j+1]=x,
 o+=f"{len(t)}\n"
open('/output/'+q[:-2]+'out','w').write(o)