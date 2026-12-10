def lis(a):
  d=[]
  for x in a:
    i=sum(y<x for y in d)
    d[i:i+1]=[x]

  return len(d)
