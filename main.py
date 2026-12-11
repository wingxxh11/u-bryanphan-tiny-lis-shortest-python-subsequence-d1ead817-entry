import os,bisect
c,=os.listdir('/input');j=map(int,open('/input/'+c).read().split()[1:]);c=open('/output/'+c[:-2]+'out','w')
for n in j:
 b=[]
 for a in map(next,[j]*n):b[bisect.bisect(b,a-1):bisect.bisect(b,a-1)+1]=a,
 print(len(b),file=c)