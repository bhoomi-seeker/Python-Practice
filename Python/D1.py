# print("hey this is bhoomi \"Girl\"\nand i am astudent")  #escape selector  \
# print("bhoomi", 5,6,7, sep="-") #separete characters

# #datatypes
# a=5.7
# b=5
# c="bhoomi"
# d=complex(4, 8)
# print(a+b)
# print(d, type(d))

# #operators
# num1=int(input("enter num1"))
# num2=int(input("enter num2"))
# print(num1+num2)
# print(num1-num2)
# print(num1**2)

# #Typecasting
# a="2"
# b="9"
# print(int(a)+int(b))   #explicit
# c=3.1
# d=4.5
# print(c+d)  #implicit int to float
# print(a+b)

# #Functions
# def paybill(bal, bill_amt):
#     if(bal>bill_amt):
#         print("Can Pay Bill")
#     else:
#         print("Can't pay Bill")
# def passfun():  # to initialize the fun but not cmplt
#     pass      
# a = int(input("enter your balance amount"))
# b = int(input("enter you bill amount"))
# paybill(a, b)

#Functions types
def avg(a=4, b=6):
    print("the avg of numbers: ", (a+b)/2)
avg() #default fun
avg(6,9) #required fun
avg(5)  #required fun

def avg1(*numbers):
    sum=0
    for i in numbers:
        sum = sum+i
    print("the avg: ", sum / len(numbers))
avg1(4,6)
avg1(2,3,4)