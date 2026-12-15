import os,bisect as b
f,=os.listdir('/input')
o=open('/output/'+f[:-2]+'out','w')
for s in list(open("/input/"+f))[2::2]:
 d=[]
 for x in map(int,s.split()):i=b.bisect_left(d,x);d[i:i+1]=[x]
 print(len(d), file=o)
