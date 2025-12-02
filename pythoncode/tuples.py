T1 = ()
T2 = (1, 2, 3)  
T3 = (1, 2.4, "kumar", 3.4j)   # index value are 0,1,2,3    or  -4,-3,-2 -1

print(T3)
print(T2)
print(T3[1])  # tuples are like static value we cannot change any value in the tuple ( not able to add, modify or delete the data )

print(type(T3))

userinfo = (101, "kumar", 29)

print("userdetails", "userid:", userinfo[0], "Name:", userinfo[1], "age:", userinfo[2])

#tuples to store the list of authorized users

authorized_user = ("admin", "developeruser", "testuser")

loginuserid = input("Enter your userid: ")

if "admin" in loginuserid:
    print("you are admin user")   
else:
    print("you are not authorized user")
    exit()










