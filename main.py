r=[]
for m in map(int,open(0).read().split()):k=sum(s<m for s in r);r[k:k+1]=m,
print(len(r))
