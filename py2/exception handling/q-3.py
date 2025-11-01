try:
    a=int(input("enter a:"))
    b=int(input("enter b:"))
    print(a+b)
except ValueError as e:
    print("please enter valid integer/number",e)
