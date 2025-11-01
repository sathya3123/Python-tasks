try:
    file=open("d:/Sathya/files(txt)/file.txt","w")
    write=file.write("hello I am sathya from madurai .\n")
    print(write)
    print("text added successfully  ")
except:
    print("already existed")


try:
    file=open("d:/Sathya/files(txt)/file.txt","a")
    append=file.write(  "I'm learning python")
    print(append)
    print("text appended successfully")
except:
    print("already completed")

try:
    file=open("d:/Sathya/files(txt)/file.txt","r")
    read=file.read()
    print(read)
    print("text readed successfully")
except:
    print("already completed")
