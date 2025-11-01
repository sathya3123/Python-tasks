class person:
    def information(self,name,country,DOB):
        print("name:",name)
        print("country:",country)
        print("DOB:",DOB)
    def age(self,age):
        print("Age:",age)
obj=person()
name=input("name")
country=input("country")
DOB=input("DOB")
age=input("age")
obj.information(name,country,DOB)
obj.age(age)
        
