import os,bisect
k,=os.listdir('/input');j=map(int,open('/input/'+k).read().split()[1:]);k=open('/output/'+k[:-2]+'out','w')
for n in j:
 b=[]
 for a in map(next,[j]*n):b[bisect.bisect(b,a-1):bisect.bisect(b,a-1)+1]=a,
 print(len(b),file=k)