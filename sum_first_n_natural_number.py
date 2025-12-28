# sum of first n natural number
n=int(input("Enter any number:"))
def sum(n):
    if(n==1):
        return 1
    else:
        return n+sum(n-1)
a=sum(n) #function call
print(a)
