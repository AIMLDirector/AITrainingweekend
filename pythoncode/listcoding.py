for i in range(10):
    print(i)

# range is a function we use for loop and iterative activity 

#range(startnumber, endingnumber, increment/decrement value)
#rangei(0,20, 2)  -- 0,2,4,6,8,10  -- 18 
#range( 10, 30, 3)   - 10, 13,16,19,22,25,28
#range(10)  -- range( 0, 10, 1)  -- 0,1,2,3,4,5,6,7,8,9

list1 = [i for i in range(10)]  


print(list1)

list2 = [i**2 for i in range(10)] 
print(list2)

fruits = ["orange", "apple","banana"]
fruits2 = [a.upper() for a in fruits]  

print(fruits)
print(fruits2)

# it will understand we are invoking a loop with for  and we are creae a variable a and a will be incremented 
# a.upper() -- upper function to conver lower case to upper case
#  
# a = orange -- a.upper() -- orange.upper() -- ORANGE
# fruits2 = ["ORANGE"]
# a = "apple" -- a.upper() -- apple.upper() -- APPLE
# fruits2 = ["ORANGE","APPLE"]
# a = "banana" -- a.upper() -- banana.upper() -- BANANA
# fruits2 = ["ORANGE","APPLE","BANANA"]
# a == loop has been end come out

fruits = ["orange", "apple","banana"]
fruits3 = [a[0-3] for a in fruits]
print(fruits3)

logs =[
    "2025.01.01 10:00:00, INFO, User login successful, user_id=123",
    "2025.01.01 10:05:00, ERROR, Database connection failed, db_server=db1",
    "2025.01.01 10:10:00, INFO, File uploaded successfully, file_name=document.pdf",
    "2025.01.01 10:15:00, WARNING, Disk space low, disk=/dev/sda1",
    "2025.01.01 10:20:00, ERROR, Timeout while accessing external API, api_url=https://api.example.com/data"
]

# filtering out the line having the word error 

error_logs = [i for i in logs if "ERROR" in i]
warning_logs= [i for i in logs if "WARNING" in i]
info_logs= [i for i in logs if "INFO" in i]



print(error_logs)
print(warning_logs)
print(info_logs)


error_logs1 = [i.split()[1] for i in logs if "ERROR" in i]


print(error_logs1)




