try:
    print("learning python")
except:
    print("error found")


try:
    print(a)
except Exception as e:
    print("error found",e)

try:
    f = open("non_existent_file.txt", "r")
except Exception as e:
    print("error found",e)

list = [1, 2, 3]
try:
    print(list[6])
except Exception as e:
    print("error found",e)
