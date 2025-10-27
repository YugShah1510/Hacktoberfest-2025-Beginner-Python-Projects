n = int(input())
m=0
c=0
for i in range(1,n+1):
    a,b = map(int , input().split())
    if a>b:
        m+=1
    elif b>a:
        c+=1
    elif a==b:
        m+=0
        c+=0
if m>c:
    print("Mishka")
elif c>m:
    print("Chris")
elif m == c:
    print("Friendship is magic!^^")
