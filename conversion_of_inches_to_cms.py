# Write a python function which converts inches to cms
n=int(input("Enter any value in inches:"))
def convert(n):
    return n*2.54
inches=convert(n)
print("The corressponding value in cms is:",inches)