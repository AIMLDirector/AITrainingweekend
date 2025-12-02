import os

file = os.listdir("/var/log")
print(file)
print("curret working directory is :", os.getcwd())

os.chdir("/var/log")
print(os.getcwd())
print(os.listdir())

# 1. write a code to validate whether the directory is present or not  , if not present create the directory
# 2. write a code to create a file inside the directory and write some data into it.
# 3. if condition to validate whether the file has any content  or not 
# 4. read the file content and check whether any error message find on that file 







