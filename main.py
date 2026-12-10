q=[]
for v in map(int,open(0).read().split()):j=sum(w<v for w in q);q[j:j+1]=v,
print(len(q))
