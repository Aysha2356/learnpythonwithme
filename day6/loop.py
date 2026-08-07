#floyd triangle 
n=int(input())
num=1
for i in range (n,n+1):
    for j in range(i):
        print(num,end=" ")
        num=num+1
    print()