#---------- SLOT-1 ----------

# double inverted commas are used to print the string in python.
print("Hello World")

#if we put a comma between two strings then it will print the string with a space in between automatically.
print("Hello World", "Dhruv")

#but if we put a plus sign between two strings then it will print the string without a space in between.
print("Hello World"+" "+"Dhruv"+" "+"19")
#This is called Concatenation, just above.

#To clear the the terminal we can use "clear".

#variables---
first_name ="Dhruv"
age = 19
print(age,first_name)

#if u want to print the type of variable we can use type() function
x= 10.5
isstudent = True
print(type(first_name))
print(type(age))
print(type(x))
print(type(isstudent))

#input function is used to take input from user.
#input("enter your name: ")
#but u can also store the input in a variable and then print it. 
name1 = input("Enter your name: ")
print("Hello, " + name1)   
#This is called Concatenation, above.

#------------- EXERSICE--1 --------------
First_name = "Tony"
Last_name = "Stark"
age = 53
height = 1.85
Is_superhero = True

superhero_name = input("Enter tony's superhero name: ")
print ("Hello,",superhero_name,"is a superhero name of",First_name,Last_name + ". He is",str(age),"years old and his height is",str(height),"meters. Is he a superhero?",str(Is_superhero),int(Is_superhero))
print(type(age))
#------- OR --------

print("First Name:", First_name)
print("Last Name:", Last_name)
print("Age:", age)
print("Height:", height,"m")
print("Is Superhero:", Is_superhero)
print(superhero_name)

#---------- SLOT-2 -----------

#Type Conversion & Type Casting---

#Type Conversion is the process of converting one data type to another data type [implicitly]
print(1 + 2.5)    # 3.5

#Type Casting is the process of converting one data type to another data type [explicitly].
print(1 + int(2.999))    # 3

#Sum Program---
a = int(input("Enter a: "))
b = int(input("Enter b: "))
sum=a+b
print("sum:",sum)      # prints the sum of a and b as sum: a+b

#String operations---
name2 = "Dhruv"
grade = 'A'              #use single inverted commas for single character strings.
print(name2.upper())     #DHRUV
print(name2.lower())     #dhruv
print(name2)             #Dhruv
#python strings are immutable, so we cannot change the string directly. But we can change it by creating a new string.
name2 = name2.upper()
print(name2)             #DHRUV

#Find Operation---

#find() function is used to find the index of a substring in a string.
# If the substring is not found, it returns -1.
print(name2.find("UV"))    # 3
print(name2.find("uv"))    # -1
print(name2.find("D"))     # 0
print(name2.find("dhruv"))  # -1

#Replace---

#replace() function is used to replace a substring in a string with another substring.
name3 = "tony stark"
name4 = "peter parker"
print(name3)
print(name4)
print(name3.replace("tony", "iron"))                  # iron stark
print(name4.replace("peter parker","spider man"))     # spider man

#Check For Precense--
print("tony" in name3)    # True
print("peter" in name3)   # False  

#write a program to take input from user and print the length of the string.
name5 = input("Enter your name: ")
print("Length of your name:", len(name5))

#---------- EXERCISE--2 -----------
prize_product_1 = float(input("Enter the price of product 1: "))
prize_product_2 = float(input("Enter the price of product 2: "))
prize_product_3 = float(input("Enter the price of product 3: "))
total_bill_amount = prize_product_1+prize_product_2+prize_product_3
print("Total bill amount:", total_bill_amount)
print("Average bill amount:", total_bill_amount/3)

superhero_name = input("Enter a superhero name: ")
starts_with_s = superhero_name.lower().startswith("s")
print("Does the name start with S or s?", starts_with_s)
