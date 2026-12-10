z=[]
for u in map(int,open(0).read().split()):a=sum(b<u for b in z);z[a:a+1]=u,
print(len(z))
