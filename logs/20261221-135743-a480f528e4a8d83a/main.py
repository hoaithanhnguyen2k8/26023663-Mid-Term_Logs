A=int(input())
a=0
b=1
max=0
if A == 0:
  print("Nhap so nguyen duong")
else:
  while b < A:
    c=a+b
    a=b
    b=c
  if b > A:
    break
print(a)  
