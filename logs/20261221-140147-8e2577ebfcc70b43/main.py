A=int(input())
a=0
b=1
max=0
if A == 0:
  print("Nhap so nguyen duong")
else:
  for i in range(1,10^5):
    c=a+b
    a=b
    b=c
    if b > A:
      max = a
      break
print(a,i)  
