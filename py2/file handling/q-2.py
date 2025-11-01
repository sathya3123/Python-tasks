def student_details():
    try:
        file=open("d:/Sathya/files(txt)/file(q-2)","a")
        name=input("Enter the name:")
        mail=input("Enter the mail:")
        mobile=input("Enter the mobile:")
        age=input("Enter the age:")
        print(file.write(name+" "+mail+" "+mobile+" "+age+" "))
        file.close()
    except:
        print("printed")
student_details()

