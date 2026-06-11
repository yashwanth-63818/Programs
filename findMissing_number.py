n=int(input("Enter a Number:"))
arr=list(map(int,input().split()))
count=0
for i in range(n+1):
    count^=i
for i in arr:
    count^=i
print(count)