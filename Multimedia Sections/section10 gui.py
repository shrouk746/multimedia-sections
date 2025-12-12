from tkinter import *
root=Tk()
root.geometry("200x200")
mybutton1=Button (root, text="my button 1").pack()
root.mainloop()

#**************************************************************************

from tkinter import *
from tkinter import ttk

root = Tk()
root.geometry("400x500")

mybutton1 = Button(root, text="my button 1").pack(pady=10)

mybutton2 = ttk.Button(root, text="my button 2").pack(pady=10)

mybutton4 = Radiobutton(root, text="option 1").pack(pady=10)

mybutton5 = ttk.Radiobutton(root, text="option 2").pack(pady=10)

root.mainloop()

#**************************************************************************

from tkinter import *
from tkinter import ttk

root = Tk()
root.geometry("400x500")

# اقدر اغير اللون tkinter, لا استطيع تغيير اللون ttk
mybutton1 = Button(root, text="my button 1", bg="blue").pack(pady=10)
mybutton2 = ttk.Button(root, text="my button 2").pack()

# عناصر موجودة في tkinter ومش موجودة في   Canvas, Listbox, Text, Toplevel, Spinbox, MessegeBox, Messege(
# عناصر موجودة في ttk ومش موجودة في tkinter==(Combobox, notebook, seprator, treeview(

root.mainloop()

#**************************************************************************

from tkinter import *
from tkinter import ttk

root = Tk()
root.geometry("400x500")

mybutton1 = Button(root, text="my button 1", bg="blue").pack()
mybutton2 = ttk.Button(root, text="my button 2").pack()


mybutton1 = Radiobutton(root, text="option 1").pack(pady=10)
mybutton2 = ttk.Radiobutton(root, text="option 2").pack(pady=10)

# يختار من قائمة منسدلة
myList = ttk.Combobox(root, values=["python", "AI", "Machine Learning", "R"]).pack()

root.mainloop()

#**************************************************************************

from tkinter import *
from tkinter import ttk
from tkinter import filedialog

# تعريف حقل الإدخال myentry يجب أن يكون خارج الدوال
root = Tk()
root.geometry("400x500")

# إنشاء حقل الإدخال (Entry) قبل استخدامه
myentry = ttk.Entry(root)
myentry.pack()
def myfile():
    # بنجيلي ملف من على الجهاز لها اضغط على الزر function
    # جعل المستخدم يحدد ملف من على جهاره
    # دخل النص من البداية واسم الملف
    file = filedialog.askopenfilename(title="open the file")

    # 1. مسح أي نص قديم في حقل الإدخال
    myentry.delete(0, END)

    # 2. إدراج المسار الجديد داخل حقل الإدخال
    # هذا السطر تم نقله إلى داخل الدالة ليتم تنفيذه عند الضغط على الزر فقط
    myentry.insert(0, file)


# تم نقل myentry و mybutton2 إلى ما بعد myentry
mybutton2 = ttk.Button(root, text="my button", command=myfile).pack()

root.mainloop()

#**************************************************************************

from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox

def hello():
    # بتطلع رسالة للمستخدم
    # اي بتعرض  الرساله لما اضغط على الزر
    # entry ميغرسلي المسح اللي موجودة جوا ال get
    messagebox.showwarning(title="hello", message="hello" + myentry.get())


def myfile():
    myfl = filedialog.askopenfilename(title="open your file")
    myentry.insert(0, myfl)


root = Tk()
root.geometry("400x500")

myentry = ttk.Entry(root)
myentry.pack()
mybutton2 = ttk.Button(root, text="my button", command=hello).pack()

root.mainloop()

#**************************************************************************

from tkinter import *
from tkinter import ttk

root = Tk()
root.geometry("200x200")
# إنشاء Combobox مع القيم
mylist = ttk.Combobox(root, values=["Python", "AI", "Machine Learning"])
mylist.pack(pady=10)

# دالة لاستخراج القيمة المحددة
def show_selection():
    selected_value = mylist.get()  # الحصول على القيمة المحددة
    print("choise:", selected_value)

# إضافة زر لعرض القيمة المختارة
button = Button(root, text="Show Selection", command=show_selection)
button.pack(pady=10)

root.mainloop()
