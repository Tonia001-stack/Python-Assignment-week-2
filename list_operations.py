# creating an empty list in python, we make use of [] after this, we can add items to it using methods like APPEND, INSERT, EXTEND e.t.c
my_list = [] # STEP 1

# my empty list (my_list) has been created next step is to append(add) the following elements: 10,20,30,40. cool isn't it😃
 
#STEP 2
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)

# STEP 3; I will be inserting the value 15 at the second position using the insert() method. Python uses 0 based indexing so index 1 will be the second positio where 15 will occupy.

my_list = [10, 20, 30, 40]
my_list.insert(1, 15)
print(my_list) 

#STEP 4; I will extend my_list with another list using the extend()method
my_list = [10, 15, 20, 30, 40]  # my current list
my_list.extend([50, 60, 70])
print(my_list) 

# STEP 5; I am going to remove the last element from my_list using pop().
my_list = [10, 15, 20, 30, 40, 50, 60, 70] # after extending my_list
removed_element = my_list.pop()
print(my_list)  
print(removed_element)  

# STEP 6; here I will sort my list in ascending order using sort() method which modifies the original list.
my_list = [10, 15, 20, 30, 40, 50, 60]
my_list.sort()
print(my_list) # note my list is already in ascending order so sorting will not change it visually.

# STEP 7 and final step😎 here, I will find and print the index of the value 30 in my_list...obviously that would be 3 because counting from index 0, 30 is in position 3
my_list = [10, 15, 20, 30, 40, 50, 60]
index_of_30 = my_list.index(30)
print(index_of_30)  

# And my task has just been completed successfuly 💻😜







