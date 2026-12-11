import os,bisect
f,=os.listdir('/input');t=map(int,open('/input/'+f).read().split()[1:]);f=open('/output/'+f[:-2]+'out','w')
for n in t:
 a=[]
 for v in map(next,[t]*n):a[bisect.bisect(a,v-1):bisect.bisect(a,v-1)+1]=(v,)
 print(len(a),file=f)