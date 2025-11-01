def read():
    try:
        file=open("d:/Sathya/files(txt)/file(q-2)","r")
        print(file.read())
        print("text readed successfully")
    except:
        print("add details to file")
    
read()  
