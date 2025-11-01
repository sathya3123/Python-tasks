year=1
semester=2
y=int(input("enter the year"))
if(y==year):
    print("you are selected 1st year")
    s=int(input("enter the semester"))
    if(s==semester):
        print("you are selected 2nd semester")
        print("subjects for 1st year 2nd semester")
        print("commerce,accounts'marketing,insurance,statistics")
    else:
        print("information mismatch")
else:
    print("you are not selected 1st year")
