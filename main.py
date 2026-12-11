import os,bisect
name,=os.listdir('/input')
stream=map(int,open('/input/'+name).read().split()[1:])
out=open('/output/'+name[:-2]+'out','w')
for count in stream:
 tails=[]
 for value in map(next,[stream]*count):
  index=bisect.bisect(tails,value-1)
  tails[index:index+1]=value,
 print(len(tails),file=out)
