n=int(input())
ans=0
for i in range(32):
    ans=(ans<<1)|(n&1)
    n>>=1
print(ans)