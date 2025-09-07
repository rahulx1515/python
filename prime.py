start = 1
stop = 11
for n in range(start, stop+1):
    s = 0
    for i in range(1, n+1):
      if n%1==0:
       s+=1
if s==2:
  print(n, end='')