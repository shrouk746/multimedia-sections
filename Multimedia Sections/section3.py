#Match
day = input("Enter a day (1-7) : ")
match day:
    case "1":
        print("Monday")
    case "2":
        print("Tuesday")
    case _:
        print("Invalid day")

#**************************************************************************
#FUNCTION: 
#without return  
def x():  
    n1=5    
    n2=10   
    n=n1+n2    
    print(n)   
x()
#**************************************************************************
#with return :  
def x():  
    n1=5   
    n2=10   
    n=n1+n2    
    return n  
n=x()  
print(n)  
#**************************************************************************
#PARAMETERS:  
#داله لجمع رقمين مدخلين من المستخدم 
def sum(x,y):
	result=x+y
	print(result)

x=float(input("enter rhe number one"))
y=float(input("enter the numer two"))
sum(x,y)

#**************************************************************************
#داله لحساب العمر بالايام 
def calculate_age(age):
	calculate=age*365
	print("your age in days is "+str(calculate)+"days")

age=int(input("enter your age"))
calculate_age(age)
#**************************************************************************
#ARGUMENT: 
def x(* args):   
    print(args)   
    print(args[1])   
    print(args[0:2])  
x('soha','ahmed',25,'mans',90)  
#---------------------------------------  
def x(** kwargs):   
    print(kwargs)  
x(first='soha',last='ahmed',age=25,address='mans') 
