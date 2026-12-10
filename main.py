import os,bisect
o=os.listdir('/input')[0]
a=map(int,open('/input/'+o).read().split())
o=open('/output/'+o[:-2]+'out','w')
next(a)
for n in a:
 t=[]
 while n:
  x=next(a);n-=1;i=bisect.bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=o)
