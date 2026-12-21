n=int(input())
for y in range(0,n+1):
  a=(n+y**2)**0.5
  if a == int(a):
    print("YES")
    break
  else:
    print("NO")
    break
