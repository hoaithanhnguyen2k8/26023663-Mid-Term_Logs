n=int(input())
if n == 0:
  print("NO")
else:
  for y in range(1,10^18):
    a=(n+y**2)**0.5
    if a == int(a):
      print("YES")
      break
    else:
      print("NO")
      break
