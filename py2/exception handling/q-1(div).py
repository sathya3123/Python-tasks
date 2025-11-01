try:
    a=int(input("enter a:"))
    b=int(input("enter b:"))
    print(a/b)
except ValueError:
    print("please enter number")
except ZeroDivisionError:
    print("please enter non zero value")
