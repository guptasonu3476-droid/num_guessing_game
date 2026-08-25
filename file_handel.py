from pathlib import Path
import os

def createfile() :
    try :
        name = input("Enter file name: ")
        file_path = Path(name)
        if not file_path.exists():
            with open(file_path, "w") as f :
                data = input("What you want to type in this file: ")
                f.write(data)
                print("File created successfully.")
        else :
            print("File name alreay exists.")
    except Exception as err :
        print(f"an error occured as {err}")
        
def readfile() :
    try :
        name = input("Enter your file name: ")
        file_path = Path(name)
        if file_path.exists():
            with open(file_path, "r") as f:
                a = f.read()
                print(a)
        else :
            print("File not exists ")
    except Exception as err :
        print(f"an error occres as {err}")


def updatefile() :
    try :
        name = input('Enter file name: ')
        file_path = Path(name)
        if file_path.exists() :
            print("Tell your response:")
            print("1. For updating file name.")
            print("2. For something appending inside file.")
            print("3. For overwriting inside the file.")
            n2 = int(input("Enter your response: "))
            
            if n2 == 1 :
                new_name = input("Enter you new file name: ")
                new_path = Path(new_name)
                if not new_path.exists():
                    file_path.rename(new_path)
                    print("file renamed successfully")
                else :
                    print("new file name alredy exists ")
            elif n2 == 2 :
                with open(name, "a") as f:
                    data = input("Enter what you want to append: ")
                    f.write(data)
                    print("appended successfully")
            elif n2 == 3:
                with open(name, "w") as f:
                    data = input("Enter what you want to overwrite: ")
                    f.write(data)
                    print("overwriting successfully")
        else :
            print("file not exists")
    except Exception as err:
        print(f"an erroe is occured as {err}")
        

def deletefile() :
    try :
        name= input("Enter file name: ")
        file_path = Path(name)
        if file_path.exists() :
            file_path.unlink()
            print("File deleted successfully")
        else :
            print("file not exists ")
    except Exception as err :
        print(f"an error occured as {err}")    
        

print("Choose your option: ")
print("1. For Createing a new file. ")
print("2. For Reading a file. ")
print("3. For Updating file. ")
print("4. For Deleting a file. ")
n = int(input("Enter your response: "))
 
if n == 1 :
    createfile()
if n == 2 :
    readfile()
if n == 3 :
    updatefile()
if n == 4 :
    deletefile()