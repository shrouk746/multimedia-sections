#if condition 
a=10
if a==10:
	print("yes")

#**************************************************************************
#if_else
a=5
if a==10:
	print("a equal 10")
else:
	print("a not equal 10")

#**************************************************************************
#لو عاوزه احط اكتر من شرط 
#if_elif_else
degree =int(input("enter the degree"))
if degree >=85:
	print("excellent")
elif degree>=75 :
	print("very good")
elif degree >=50 :
	print("accpted")
else:
	print("fail")

#**************************
employee="Mhmd"
rate=4
salary=1000
if rate>= 5:
	print("your rate is excellent")
elif rate >= 3:
	print("your rate is very good")
elif rate>=2:
	print("your rate is bad")
else:
	print("your rate is very bad")
#**************************************************************************
#and 
#الشرطين لازم يتحققوا مع بعض 
employee="mhmd"
rate=4
experince=2
salary=1000
if rate >=3 and experince == 2:
	newsalary=salary+200
	print("your salay will incress 200 pounds")
else:
	print("your salary will still the same")
	
#**************************************************************************
#لو عاوزه احط شرطين ولو شرط واحد بس اتحقق ينفذ الأوامر 
#or
employee="mhmd"
rate=4
experince=2
salary=1000
if rate >=3 or experince >2:
	newsalary=salary+200
	print("your salay will incress 200 pounds")
else:
	print("your salary will still the same")

#**************************************************************************
#NOT  
a=33
b=200
if not a>b:
	print("a is greater than b")
else:
	print("false")

#**************************************************************************
#NESTED IF: 
age=22 
name='soha' 
if(age>20):   
  if(name=='soha'):     
    print('true')
  else:  
    print('false') 
else:   
     print("no")
	 
#**************************************************************************
#while
i=1
#طول ما العداد أقل من أو يساوى 10 يطبع الاول بعدين يزود واحد
while i<=10:
	print(i)
	i=i+1             #i+=1
	
#**************************************************************************
# لو عاوزه اطبع كلمه او جمله عدد مرات معين 
i=1
x="hello"
while i<=10:
	print(x)
	i+=1

#**************************************************************************
#continue
#لو العداد بيساوى 8 بعمل skip  للعدد 8 ومش بطبعه 
i=1
while i<=10:
	i+=1
	if i ==8:
		continue
	print(i)

#**************************************************************************
#لو العداد يساوى 8 اعمل break يعنى أخرج ومتكملش
i=1
while i<=10:
	i+=1
	if i==8:
		break
	print(i)
	
#**************************************************************************
#For
# لو عملت for loop على نص معناها أن هطبع كل حرف لوحده 
for name in "Ahmed":
	print(name)

#************************
#ممكن اعمل loop على string ولكن المستخدم هو اللى يدخله
x=input("enter your name")
for name in x:
	print(name)

#**************************************************************************
#ممكن اعمل loop على list 
L=["pytho","php","java"]
for i in L:
	print(i)

#**************************************************************************
# لو عاوزه اعمل loop على ارقام
for i in range(5):
	print(i)

#*********************
#ممكن تاخد رقمين البدايه والنهايه 
for i in range(5,10):
	print(i)
	
#**************************************************************************
#continue and break
for i in range(5):
	if i==3:
		continue
	print(i)
#*********************
	if i==7:
		break
	print(i)
	
#**************************************************************************