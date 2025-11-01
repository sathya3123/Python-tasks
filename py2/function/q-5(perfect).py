def perfect(*a):
    for n in a:
        sum=0
        for i in range(1,n):
            if(n%i==0):
                sum+=i
        if(sum==n):
           print(n,"perfect number")
        else:
            print(n,"not perfect")
perfect(45,28,6,16)

