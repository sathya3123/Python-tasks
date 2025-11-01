h=int(input("enter the classes held"))
att=int(input("enter the classes attended"))
print("classes held",h)
print("classes attended",att)
a=att/h*100
if(a>=75):
    print("student allowed for exam")
else:
    print("student not allowed for exam")
