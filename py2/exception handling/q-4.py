try:
    a=(input("enter a:"))
    b=(input("enter b:"))
    c=a+int(b)
    print(c)
except TypeError:
    print("enter numerical value")
except ValueError:
    print("enter value ")
    
