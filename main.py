from pathlib import Path
import os

def createfile():
    try:
        name=input("enter file name:")
        path=Path(name)
        if not path.exists():
            with open(path,"w") as fs:
                data=input("enter data to insert in your file:")
                fs.write(data)
            print("file created")
        else:
            print("Error: file name already exists")
    except Exception as err:
        print("an error occured:",err)


def readfile():
    try:
        name=input("enter the file you want to read:")
        path=Path(name)
        if path.exists():
            with open(path,"r") as fs:
                content= fs.read()
                print(f"your file content is \n {content}")
        else:
            print("Error: file doesnt exist")
    except Exception as err:
        print("an error occured:",err)

def updatefile():
    try:
        name=input("enter the file you want to update:")
        path=Path(name)
        if path.exists():
            print("operations")
            print("1) Renaming the file")
            print("2) Appending the file")
            print("3) Overwriting the file")

            choose=int(input("enter you option:"))

            if choose==1:
                rename=input("enter the new name:")
                new_path=Path(rename)
                if not new_path.exists():
                    path.rename(new_path)
                    print("renamed successfully")
                else:
                    print("file already exists")
            elif choose==2:
                with open(path,"a") as fs:
                    data=input("enter the data you want to append:")
                    fs.write(" \n"+data)
                print("file appended successfully")
            elif choose==3:
                with open(path,"w") as fs:
                    data=input("enter the data to overwrite:")
                    fs.write(" \n"+data)
                    print("successfully overwritten")
    except Exception as err:
        print("an error occured:",err)
                
                

def deletefile():
    try:
        name=input("enter your file name:")
        path=Path(name)
        if path.exists():
            path.unlink()
            print("file deleted successfully")
        else:
            print("Error:file doesnt exist")
    except Exception as err:
        print("an error occured:",err)
    

print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

a=int(input("\nenter your response:"))

if a==1:
    createfile()
elif a==2:
    readfile()
elif a==3:
    updatefile()
elif a==4:
    deletefile()


