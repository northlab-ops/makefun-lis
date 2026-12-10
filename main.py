p=[]
for t in map(int,open(0).read().split()):i=sum(s<t for s in p);p[i:i+1]=t,
print(len(p))
