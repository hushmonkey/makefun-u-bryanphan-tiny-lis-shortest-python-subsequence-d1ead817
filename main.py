import os,bisect as b
f='/input/'+os.listdir('/input')[0]
o=open('/output/'+f[7:-2]+'out','w')
for s in list(open(f))[2::2]:
 d=[]
 for x in map(int,s.split()):i=b.bisect_left(d,x);d[i:i+1]=[x]
 print(len(d), file=o)
