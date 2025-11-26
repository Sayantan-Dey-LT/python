import os
import shutil
path = os.getcwd()
file = os.listdir(path)
print(file)

newpath = r"C:\Users\Administrator\Desktop\Python\Day4\New folder\new"

for i in file:
    filename = f"{path}\{file[i]}"
    if os.path.getsize(filename)<25000:
        shutil.move(filename,f"{newpath}\{file[i]}")
        
        
