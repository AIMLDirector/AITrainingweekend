# condition statement for validation and decision making
# simple if condition with out any validation 

if True:  # always the condition has met
    print("It's true!")

a = 10
b = 20

if a > b:  # condition is false 
    print("a is greater than b")

# if <condition > :
#     <statements to be executed if condition is true>

if a > b:  # condition is true or false 
    print("a is greater than b")
else:
    print("a is not greater than b")


age = 20

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote yet.")

mark = 85

# Multiple if condtion to validate the data
if mark >= 90:
    print("Grade: A")
elif mark >= 80:
    print("Grade: B")
else:
    print("Grade: C or below")


mark1 = int(input("Enter your mark: ")) 
print("Your mark is:", mark1)

if mark1 >= 90:
    print("Grade: A")
elif mark1 >= 80:
    print("Grade: B")
elif mark1 >= 70:
    print("Grade: C")
elif mark1 >= 60:
    print("Grade: D")
else:
    print("Grade: F")


a = 10
b = 20
c = 30
if a > b and a > c:  # validation 2 condition in one short and both has to be meet # failed
    print("a is the largest")
elif b > a and b > c:   # failed
    print("b is the largest")
else:
    print("c is the largest")

if a > b or a > c:  # validation 2 condition in one short and any one has to be meet # failed
    print("a is the largest")
elif b > a or b > c:  # one condition passed and one condition failed
    print("b is the largest")
else:
    print("c is the largest")

list_user = [ "developeruser", "testuser"]

login_user = input("Enter your login user id: ")

if not login_user in list_user:  
    print("you are not authorized user")
    exit()
else:
    print("you are authorized user") 












