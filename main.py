import os,bisect
y,=os.listdir('/input');x=map(int,open('/input/'+y).read().split()[1:]);y=open('/output/'+y[:-2]+'out','w')
for a in x:
 b=[]
 for n in map(next,[x]*a):b[bisect.bisect(b,n-1):bisect.bisect(b,n-1)+1]=n,
 print(len(b),file=y)