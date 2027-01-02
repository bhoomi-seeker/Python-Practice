# #f string
# name=input("Enter your name: ")
# country = input("enter your country")
# txt = (f"hello {name}, so u are from {country}")
# print(txt)

# #docstring
# def docstring(n):
#     '''hello this is bhoomi studying about docstring which is applicable only after def function'''
#     print(n+2)
# docstring(2)
# print(docstring.__doc__)

#factorial and fibonacci
def fact(n):
    if n==0 or n==1:
        return 1;
    else:
        return (n*fact(n-1));
print(fact(4))

def fab(n):
    if n==0 or n==1:
        return n;
    else:
        return (fab(n-1)+fab(n-2));
print(fab(5))