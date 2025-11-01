for j in range(1,1000):
    n=j
    sum=0
    for i in range(1,n):
        if(n%i==0):
            sum=sum+i
    if(sum==n):
        print("perfect number")
    else:
        print("not perfect number")

