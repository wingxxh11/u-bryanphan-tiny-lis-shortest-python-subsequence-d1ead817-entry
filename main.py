import os,bisect
i,=os.listdir('/input');j=map(int,open('/input/'+i).read().split()[1:]);i=open('/output/'+i[:-2]+'out','w')
for a in j:
 b=[]
 for n in map(next,[j]*a):b[bisect.bisect(b,n-1):bisect.bisect(b,n-1)+1]=n,
 print(len(b),file=i)