import os, bisect
c,=os.listdir('/input');
b=open('/input/'+c).read().split('\n');
c=open('/output/'+c [:-2]+'out','w')
for a in b[2::2]:
 i= []
 for n in map(int,a.split()):i[bisect.bisect(i,n-1): bisect.bisect(i,n-1)+1]=n,
 print(len(i), file=c)