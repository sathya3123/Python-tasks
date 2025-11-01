aptitude=int(input("enter your marks"))
if(aptitude>=85):
    print("youare selected for GD")
    GD=int(input("enter your marks"))
    if (GD>=90):
        print("you are selected for tech")
        technical=int(input("enter your marks"))
        if (technical>=80):
            print("you are selected for HR")
            HR=int(input("enter your marks"))
            if (HR>=95):
                print("you are selected")
                print("welcome to the company")
            else:
                print("you are not selected")
        else:
            print("you are not selected")
    else:
        print("you are nott selected")
else:
    print("you are not eligible")
