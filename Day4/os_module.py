#OS module
#The OS module in python provides functions for interacting with the operating system

import os

#getcwd(): to get the current working directory
print(os.getcwd())

#chdir() : changing the current working directory
##print(r"Current working directory before:", os.getcwd())
##os.chdir(r"C:\Users\Administrator\Desktop\Python\Day3")
##print(r"Current working directory after:", os.getcwd())

#mkdir() : creating a new directory
#this method creates a single directory, it will raise an error if
#the parent directory doesn't exist
##path= r"C:\Users\Administrator\Desktop\Python\Day5"
##os.mkdir(path)
##print("Directory created")


#makedirs()
#this method is used to create dictionary recursively
#if any intermediate-level directory is missing, this method will create
#them all


##path= r"C:\Users\Administrator\Desktop\Python\Day5\f1\f2\f3"
##os.makedirs(path)


#listdir(): listing all files and directories

path=r"C:\Users\Administrator\Desktop"
##files = os.listdir()
files = os.listdir(path)
print(files)

#os.remove(path) to remove a file
#os.rmdir(path) will delete a folder

#os.rename(old_path,new_path) to rename a file or directories

#os.path.exists() --> checks if path is there or not, returns bool


#The shutil module --> use this module for copy and move
import shutil

#shutil.copy(old_path,new_path) --> for copying
#shutil.move(old_path,new_path) --> for moving














