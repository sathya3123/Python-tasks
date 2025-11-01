for j in range(1,100):
    n=j
    sum=0
    for i in str(n):
        sum=sum+int(i)
    print(sum)

    sum1=1
    for i in str(n):
        sum1=sum1*int(i)
    print(sum1)

    if(sum+sum1==n):
        print("special two digit",n)





