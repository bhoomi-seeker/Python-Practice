# #strings (are immutable) Methods
# a="Mangos"
# print(len(a))
# print(a[0:3])
# print(a[:3])
# print(a[:-3])
# print(a[-5:-2])

# nm="!!Harry  Harry!!!"
# print(nm[-4:-2])
# print(nm.upper())
# print(nm.lower())
# print(nm.rstrip("!"))
# print(nm.replace("Harry", "bhoomi"))
# print(nm.count("Harry"))

# bloghanding="introductIon of pythOn which is very essential language to learn if you ar interested in aiml"
# print(bloghanding.capitalize())  #capitalizes first letter
# print(bloghanding.istitle())
# print(bloghanding.title())

# #if else
# n= int(input("enter a number"))
# if(n==0):
#     print("number is zero")
# elif(n==999):
#     print("number is special")
# elif(n==999):
#     print("number is pos")
# elif(n>0):
#     if(n>0 and n<10):
#         print("number is between 1-9")
#     else:
#         print("number is +ve")
# else:
#     print("number is negative")
     
# import time
# timestamp = time.strftime("%H:%M:%S")
# print(timestamp)

# n = int(input("Enter a number: "))
# for i in range(n, 20, 5):  #3range
#     print(i)
    
# color = ["red", "blue", "green"]
# for colors in color:
#     print(colors)
#     for i in colors:
#         print(i)
        
# a=int(input("enter a no:"))
# while(a>30):
#     print(a)
#     print(input("enter another no:"))
# else:
#     print("this is else")
    
# i = int(input("enter a number"))
# while(i<=40):
#     print(i)
#     i = i+1
    
# for i in range(15):
#     if(i==10):
#         break
#     print("5 X", i+1, "=", 5*(i+1))
# print("loop ke bahar ja")

for i in range(15):
    if(i==10):
        print("skip the iteration")
        continue
    print("5 X", i, "=", 5*(i))