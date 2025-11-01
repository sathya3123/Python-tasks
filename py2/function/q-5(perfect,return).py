def perfect(*a):
    li=[]
    for n in a:
        sum=0
        for i in range(1,n):
            if(n%i==0):
                sum+=i
        if(sum==n):
           li.append(n)
    return
        
z=perfect(45,28,6)
print(z)
