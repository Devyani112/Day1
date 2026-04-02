# math = 50
# name = "Devyani"
# pi = 3.14
# result = True
# print(type(math))
# print(type(name))
# print(type(pi))
# print(type(result))


# math = 50
# name = "Devyani"
# pi = 3.14
# result = True
# print(id(math))
# print(id(name))
# print(id(pi))
# print(id(result))


# math = 50
# chem = 50
# print(id (math))
# print(id(chem))


# math = 50 #new memory
# chem = 50
# phy = 50
# hindi =40
# print(id(math))
# print(id(chem))
# print(id(phy))
# print(id(hindi))


# list = [[1,2,3],
#        [4,5,6],
#        [7,8,9]]
# ---------

# list[row][col]
# list[0][0] = 1
# list[1][1] = 5
# list[2][2] = 9
# if i == j:
#     sum += i


# print(2+2)
# print("2"+"2")
# val1 = input("Enter value of val1 :")#2
# val2 = input("Enter value of val2 :")#4
# print (val1+val2)


# print(int(3.14))
# #print(int()10+5j)
# print(int(True)) #=1
# print(int(False)) #=0
# #print(int("4.22"))
# print(int("4"))
# #print(int("prashant"))
# we can not convert complex value to int
# we cant not convert floting point value stringf to int
# can't convert string name ti int'''


# flot()used to convert 
# print(float(3))#3.0
# #print(flot(50+2j))
# print(float(True))# 1.0
# print(float(False))# 0.0
# print(float(4.22))
# print(float("4"))
# #print(foat("name"))
# we can not convert complex value to float
# can't convert string name to float


# # comnplex() used to convert
# print(complex(3))
# print(complex(12,5))
# print(complex(True))
# print(complex(False))
# print(complex("5"))
# print(complex("5.6"))
# #print(complex("name"))
# print(complex(5,-3))
# print(complex(True,False))


# #bool()is used to convert
# print(bool(0))# False
# print(bool(15))# True
# print(bool(3.14))# True
# print(bool(0.0))# False
# print(bool(1+2j))# True
# print(bool(0+0j))# False
# print(bool(-1))# True
# print(bool(False))# False
# print(bool(True))# True


# val1 = int(input("Enter the value of val1:"))#100
# val2 = int(input("Enter the value of val2:"))#200
# print("Before swapping val1 =", val1, "val2 =", val2)
# temp = val1 # temp = 100
# val1 = val2 # val2 = 200
# val2 = temp # val2 = 20
# print("before swapping val =",val1,"val2=",val2)


# a=100
# b=200






# p1 = int(input("Enter the marks of p1:"))
# p2 = int(input("Enter the marks of p2:"))
# p3 = int(input("Enter the marks of p3:"))
# total = p1+p2+p3
# percentage = total/3.0
# print("Total =", total)
# print("percentage=",percentage)


# p_amount = int(input("Enter principal amount :"))#100000
# roi = int(input("Enter Rate of interest:"))#10
# time = int(input("Enter the duration of loan amount: "))#1

# si = p_amount*roi*time/100
# print("simple interest=",si)


# height = float(input("Enter height of user in feet"))
# inch = height*12 # 5
# cm =inch*2.54
# print("Inch=",inch)
# print("cemtimeter=",cm)


# num = 123 # num = 321
# a = num % 10 # a=3
# num= num // 10 #num =12
# b = num % 10 # b=2
# c = num // 10# c=1
# rev = a*100+b*10+c*1 #300+20+1 =321
# print(rev)

# #123456
# num = 123456
# a = num %10 # a=6
# num = num //10 #num =12345
# b = num % 10 #b=



# a = 10
# b = 15
# print(a is b)#True
# print(a is not b)#False


# name = "help4code"
# print("z" in name)
# print("p"in name)


#WAP to accept any one no and check pos, neg and zero
# no = int (input("Enter any one number:"))#-4
# if no>0:
#     print("Positive number")
# if no<0:
#     print("Negative number")
# if no==0:
#     print("number is zero")        


# n1 = int(input("Enter the value of n1:"))
# n2 = int(input("Enter the value of n2"))
# n3 = int(input("Enter the value of n3:"))
# n4= int(input("Enter the value of n4:"))
# n5= int(input("Enter the value of n5:"))

# if n1>n2 and n1>n3 and n1>n4 and n1>n5:
#     print("n1 is greater=",n1)
# if n2>n1 and n2>n3 and n2>n4 and n2>n5: 
#     print("n2 is greater =",n2)   
# if n3>n1 and n3 and n3>n4 and n3>n5: 
#     print("n2 is greater =",n3) 
# if n4>n1 and n4>n3 and n4>n4 and n4>n5:  
#     print("n2 is greater =",n4)   
# if n5>n1 and n5>n3 and n4 and n5>n5: 
#     print("n2 is greater =",n5)   


# username = input("Enter username :")
# password = input("Enter password :")
# if username == password:
#         print('Login successful')
# else:
#         print("Invalis credential")


#WAP to accept phy,chem,and maths sybject marks calculate total and generate and if greater then equal to 60 and gender is equal to male so he is eligible  for placement else eligible for data entry job
# Input marks
# phy = float(input("Enter Physics marks: "))
# chem = float(input("Enter Chemistry marks: "))
# maths = float(input("Enter Maths marks: "))

# gender = input("Enter gender (male/female): ").strip().lower()
# total = phy + chem + maths
# percentage = total / 3
# print("Total marks =", total)
# print("Percentage =", percentage)
# if percentage >= 60 and gender == "male":
#     print("Eligible for placement")
# else:
#     print("Eligible for data entry job")


#nested if else :#WAP to accept value of A,B,C and find max value
# a = int(input("Enter A: "))
# b = int(input("Enter B: "))
# c = int(input("Enter C: "))

# if a > b:
#     if a > c:
#         print("Max value is:", a)
#     else:
#         print("Max value is:", c)
# else:
#     if b > c:
#         print("Max value is:", b)
#     else:
#         print("Max value is:", c)


#WAP monday to saturday is working day and if it is sunday its weeked
# day = input("Enter your day name :")

# if day =="saturday" or day =="SATURDAY" or day =="sunday" or day =="SUNDAY":
#     print("weekend")
# else:
#     print("working day")


#if you acceept any one chracter from keyboard and check it is in upper case ,lowwer case,digit and special symbol so print message with respect to entered value
# ch = ord(input("Enter any chracter"))#A = 65

# #ord function used to convert in ASCII code
# if ch>65 and ch<91:
#     print("Your entered chracter is in upper case")
# elif ch>=97 and ch<=122: 
#     print("Your entered charcter is in lower case")
# elif ch>=48 and ch<=57: #
#     print("Your entered charcter in dight")
# else:
#     print("Your entered charcter is in special syambol")    


#WAP for change calculation with respect to trotal amonut

# Amount = int (input("Please Enter Amount for withdraw:")) #785
# print("100 notes=",Amount//100)
# print("50 notes=",Amount% 100//50)
# print("20 notes=",(Amount% 100//50)//20)
# print("10 notes=",(((Amount%100)%50)%20)//10)
# print("5 notes =",((((Amount %100)%50)%20)%10)//5)
