#print
#طباعة جمله واحده
print("welcome to python")
#نستخدم الفاصلة المنقوطة (;) للفصل بين الأوامر في سطر واحد.
#print("i love python") print("i love php")
print ("i love python") ; print("i love php")
#داله محجوزه ف اللغه يجب كتابتها بحروف صغيره
#Print("i love python")

#**************************************************************************
#Variables
#مجرد مكان لتخزين البيانات فى الذاكره

#string
#يستخدم لتخزين البيانات النصيه
name="shrouk"
name='shrouk'
#triple quotes لتخزين نص متعدد  الاسطر 
x="""a
b
d
e
"""
print(name)
print(x)
#ف بايثون ببدأ عدد index من الصفر
#علشان اطبع اول حرف ف الكلمه 
print(name[0]) 
#لطباعه تانى حرف ف الكلمه 
print(name[1])
#علشان اطبع اخر حرف ف الكلمه 
print(name[-1])
#الحرف اللى قبل الأخير 
print(name[-2])
#لطباعه ا لكلمه كلها من الاول للاخر 
print(name[0:])
#لطباعه من الحرف الاول للثالث 0,1,2 
print(name[0:3])

#**************************************************************************
#string methods 

#index()
#بترجع موقع الحرف او اول ظهور للكلمه 
x="hello world"
print(x.index("o"))
#هيطبع الكلمه دى بتبدا من index رقم كام 
print(x.index("world"))

#************************
#upper()
#تحويل كل الحروف الى capital
name="hello world"
print(name.upper())

#************************
#lower()
#تحويل كل الحروف الى small
name="HELLO WORLD"
print(name.lower())

#************************
# capitalize()
#اول حرف ف االجمله كبير فقط 
name="hello world"
print(name.capitalize())

#************************
#title()
#اول حرف فى كل كلمه فى الجمله كبير 
name="hello world"
print(name.title())

#************************
# isupper / is lower 
#بترجع ب true أو false حسب حاله الحروف
name="hello world"
print(name.islower())

#**************************************************************************
#integer
x=5
print(x)
x=5+5
print (x)
#محاوله دمج رقم مع قيمه نصيه خطأ  
#z=5+"5"
#print(z)

#لو عاوزه ادمج نص مع رقم
#str()
#تحويل الناتج الرقمى الى قيمه نصيه قبل الطباعه 
#print(5*5+years) type error
print (str(5*5)+"years")

#**************************************************************************
#float
x=4.5
print(x)

#boolean
#تحتمل قيمتين True or False

#**************************************************************************
#concatenation (+)

name="ahmed"
#print("welcome, name in the game")
print("welcome,"+name+"in the game")

#**************************************************************************
#input function()
#الحصول على بيانات من المستخدم وتخزينها فى متغير 
#دايما تكون قيمه  داله input من النوع النصى
name=input("Enter your name")
age=input("Enter your Age")
print ("your name is "+name)
print ("your age is "+age)

num1=int(input("enter number 1"))
num2= int(input("enter number 2"))
result=num1+num2
print(result)

#**************************************************************************
#list []
#بتاخد قيم نصيه ورقميه وممكن اعمل list جوا list وبتاخد قيم boolean
L=["ahmed",1,True,10.5,[1,2,3,[4,5,6]]]
#لطباعه list كلها
print(L)
#لطباعه اول عنصر فى list
print(L[0])
#لطباعه عنصر من list جوا list
print(L[4][3][0])

#************************
#علشان اغير قيمه جوا list
x=["ahmed",1,True,10.5]
x[0]="Mohamed"
print(x)
#************************
#لاضافه عنصر جوا list لكنها بتضيف العنصر ف الاخر
#append()
X=[1,2,3]
X.append(4)
X.append("mohamed")
#************************
#داله لاضافه عنصر لكن بحدد مكان العنصر اللى هضيفه فيه
#insert()
Z=['a','b','c']
Z.insert(0,1)
Z.insert(2,'d')
print(Z)
#************************
#علشان اعمل دمج بين 2list  يعنى اجمعهم ف list واحده 
#extend()
x=[1,2,3]
z=[4,5,6]
#هضيف عناصر xالاول بعدين عناصر z
x.extend(z)
print(x)
#هنا العكس
z.extend(x)
print(z)
#************************
#علشان ارتب عناصر list
#لو ارقام هتكون من الصغير للكبير 
#لو حروف هتبدأ من a-z
#sort(reverse=false)
x=[4,3,5,2,10,7]
x.sort()
print(x)
z=["zyad","ahmed","tamer"]
z.sort()
print(z)
#علشان ارتب من الكبير للصغير 
#والحروف من z-a
#sort(reverse=true)
x=[4,3,5,2,10,7]
x.sort(reverse=True)
print(x)
z=["zyad","ahmed","tamer"]
z.sort(reverse=True)
print(z)
#************************
#لحذف عنصر من list
#remove()
x=[1,2,3,4]
x.remove(2)
print(x)
#************************
#لحذف عناصر list كلها
#clear()
x=[1,2,3,4]
x.clear()
print(x)
#**************************************************************************
#split()
#عباره عن داله بتحول string إلى list 
pro_lan="python php html css  javascript "
#هنا اقواس الداله فاضيه فهيعتبر المسافه هى الفاصل بين كل كلمه وكلمه افتراضى
print (pro_lan.split())

pro_lan="python_php_html_css"
#هنا اقواس الداله فيها _ فهيعتبرها هى الفاصل بين كل كلمه وكلمه 
print(pro_lan.split("_"))
#هنا حطيت  حرف h علشان يفصل كل كلمه من عنده 
print(pro_lan.split("h"))

#**************************************************************************
#tuple ()
#مينفعش أن انا اعدل على tuple
X=("ahmed",1,2,3)
#X[0]="Mohamed"
print(X)
print(X[0])

#**************************************************************************
#dictionary {}
info={
"name":"ahmed",
"age":23,
"country":"Egypt"
}
print(info)
print(info["name"])
print(info.get("id","not found"))

#**************************************************************************
