l1 = []
l2 = [1, 2.4, "kumar", 3.4j]   # index value are 0,1,2,3    or  -4,-3,-2 -1 
# list we can able to add , modify, delete the data 

 
print(l2)
print(l2[2])


print(l2[-1])

# for i in l2:
#     print(i)

# add value to the list 
l2.append(6) # append will add the value at the end of the list
print(l2)

l2.insert(2, "python")  # l2.insert(index, value )
print(l2)

fruits = ["orange", "apple","banana"]  # 0,1,2   
print(fruits)
fruits.append("grapes")
print(fruits)
fruits.insert(1,"kiwi")
print(fruits)
fruits.remove("banana")
print(fruits)
fruits.pop()  # by default it will remove the last value
print(fruits)
fruits.clear() # it will remove all the values from the list
print(fruits)

fruits1 = ["orange", "apple","banana"]
fruits1.sort()
print(fruits1)
fruits1.sort(reverse=True)  # it will sort the data in reverse order
print(fruits1)

l4 = [5,3,8,1,4]    
l4.sort()
print(l4)

l5 = l4.copy()  # it will create the copy of the list
print(l5)

l6 = l1 + l2  + l4 +l5 + fruits1
print(l6) 
# list : append,insert, remove, pop, clear, sort, copy 












