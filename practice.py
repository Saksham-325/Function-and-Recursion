def fun():
    a=int(input("Enter any number:"))
    b=int(input("Enter any number:"))
    c=int(input("Enter any number:"))
    if(a>b and a>c):
        print("The greatest is:",a)
    elif(b>a and b>c):
        print("The greatest is:",b)
    else:
        print("The greatest is:",c)
fun()
fun()