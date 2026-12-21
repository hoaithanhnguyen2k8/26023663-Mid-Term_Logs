A=int(input())
a=0
b=1
max=0
for i in range(1,10^5):
  c=a+b
  a=b
  b=c
if b > A:
  max=b
print(b, i) 
    
  
