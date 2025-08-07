#create an empty list
my_list =[]

#Append elements 10,20,30,40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

#insert 15 at the second Position
my_list.insert(1, 15)

#ectend list with 50,60,70
my_list.extend([50, 60, 70])

#pop last element
my_list.pop()

#sort list in ascending order
my_list.sort()

#Find index of 30 & print
index_of_30 = my_list.index(30)
print("Index of 30 is: ", index_of_30)


