def classifyNumber(n):
  a=0
  if n = 0
  for i in range(1,int(n*0.5)+1):
    if n % i == 0:
        a+=i
  if a == 0:
    return -1
  elif a == n:
    return 0
  elif a < n:
    return -1
  elif a > n:
    return 1
    

n = int(input())
print(classifyNumber(n))