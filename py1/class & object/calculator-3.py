a=int(input("enter the number"))
b=int(input("enter the number"))
class calc():
    def add(s,a,b):
        c=a+b
        print("add vaalue is",c)
    def sub(s,a,b):
        c=a-b
        print("sub vaalue is",c)
    def mul(s,a,b):
        c=a*b
        print("mul vaalue is",c)
    def div(s,a,b):
        c=a/b
        print("div vaalue is",c)
obj=calc()
obj.add(a,b)
obj.sub(a,b)
obj.mul(a,b)
obj.div(a,b)
