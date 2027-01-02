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

# #Functions types
# def avg(a=4, b=6):
#     print("the avg of numbers: ", (a+b)/2)
# avg() #default fun
# avg(6,9) #required fun
# avg(5)  #required fun

# def avg1(*numbers):  #keyword fun
#     sum=0
#     for i in numbers:
#         sum = sum+i
#     print("the avg: ", sum / len(numbers))
# avg1(4,6)
# avg1(2,3,4)
 
# #Lists  --> can have diff data types
# l = ["bhoomi", 45, 51, "pass"]
# print(l)
# print(l[-3])
# print(l[len(l)-3])  #==> 4-3=1 i.e 45
# print(type(l))
# if("bhoomi" in l):
#     print("yes")
# else:
#     print("no")
    
list = [23, 45,1, 22, 90]
list.sort(reverse=True)  #=>for descending order
# print(list.reverse())
print(list)

#sets --> unordered ingore same data
s={"bhoomi", 2, 4, 2, "Ankita"}
print(s)
c1={"bhoomi", "shikha", "ankita", "namiya"}
c2={"bhoomi", "shikha", "palak", "ayushi"}
print(c1.union(c2))
print(c1.intersection(c2))
print(c1.symmetric_difference(c2))
print(c1.difference(c2))
print(c1.clear())