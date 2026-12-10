t=[]
for x in map(int,open(0).read().split()):i=sum(y<x for y in t);t[i:i+1]=x,
print(len(t))
