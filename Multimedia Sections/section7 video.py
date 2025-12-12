#تشغيل الفيديو
import cv2
#عملت متغير اسمه cap
#فتح ملف الفيديو باستخدام cv2.VideoCapture
cap = cv2.VideoCapture('WhatsApp Video 2024-11-10 at 1.21.52 AM.mp4')
while(cap.isOpened()): # بشوف الفيديواذا تم فتحه 
# frame=> لو تم فتح الفيديو اقرأه وخزنه فى متغير  
#لو تم القراءه بنجاح 
# ret => الراجع هيكون ب ترو
    ret,frame=cap.read()
    if ret==True:
#cv2.imshow=> إذا تم قراءة الإطار بنجاح، يتم عرضه في نافذة باستخدام 
        cv2.imshow('frame',frame)
#الانتظار 25 ملي ثانية لكل مشهد ف الفيديو، 
# q=> اذا تم الضغط عليه يتم الخروج من الفيديو       
        if cv2.waitKey(25) & 0XFF == ord('q'):
            break
#اغلق عمليه التقاط الفيديو وتشغيله
cap.release()
#اغلق جميع النوافذ المفتوحه 
cv2.destroyAllWindows()

# **************************************************************************

#تقسيم الفيديوالى صور 

import cv2
import os # استذعاء المكتبه للتعامل مع الملفات والمجلدات 
import shutil # استدعاء المكتبه لإدارة الملفات والمجلدات ، مثل حذف المجلدات

filename ='WhatsApp Video 2024-11-10 at 1.21.52 AM.mp4'
#لو كان الفولدر outputموجود 
#shutil.rmtree=> احذفه باستخدام 
if os.path.exists('output'):
    shutil.rmtree('output')
    
#إنشاء  فولدر جديد لحفظ الفيديو فيه كصور   
os.makedirs('output')    
 #فتح ملف الفيديو باستخدام cv2.VideoCapture
cap=cv2.VideoCapture(filename)
# count => يتم استخدامه لتسمية الصور بشكل متسلسل 
# (frame0.jpg, frame1.jpg، وهكذا).     
count = 0
#while cap.isOpened() => بداية حلقة لا تتوقف إلا إذا تم إغلاق الفيديو.
while (cap.isOpened()):
#ret => True  إذا تم قراءة المشهد بنجاح
#frame = يحتوى على مشاهد الفيديو
    ret,frame=cap.read()
    if ret == True:
        cv2.imshow('Vedio',frame)
#حفظ المشهد كصورة داخل الفولدر output مع اسم frame0.jpg، frame1.jpg، وهكذا.
        cv2.imwrite("./output/frame%s.jpg" % count ,frame)
        # زيادة العداد
        count = count + 1
#الانتظار لمدة 10 مللي ثانية بين الإطارات
#إذا تم الضغط على المفتاح "q"، يتم الخروج من الحلقة.

        if cv2.waitKey(10) & 0XFF == ord('q'):
            break
    else:
        break    
#اغلق عمليه التقاط الفيديو وتشغيله
cap.release()
#اغلق جميع النوافذ المفتوحه 
cv2.destroyAllWindows()
      
     
#**************************************************************************

# تسميه الصور باسم التاريخ والوقت 
       

import cv2
import os # استذعاء المكتبه للتعامل مع الملفات والمجلدات 
import shutil # استدعاء المكتبه لإدارة الملفات والمجلدات ، مثل حذف المجلدات
from datetime import datetime
filename ='WhatsApp Video 2024-11-10 at 1.21.52 AM.mp4'
#لو كان الفولدر outputموجود 
#shutil.rmtree=> احذفه باستخدام 
if os.path.exists('output'):
    shutil.rmtree('output')
    
#إنشاء  فولدر جديد لحفظ الفيديو فيه كصور   
os.makedirs('output')    
 #فتح ملف الفيديو باستخدام cv2.VideoCapture
cap=cv2.VideoCapture(filename)
# count => يتم استخدامه لتسمية الصور بشكل متسلسل 
# (frame0.jpg, frame1.jpg، وهكذا).     
count = 0
#while cap.isOpened() => بداية حلقة لا تتوقف إلا إذا تم إغلاق الفيديو.
while (cap.isOpened()):
#ret => True  إذا تم قراءة المشهد بنجاح
#frame = يحتوى على مشاهد الفيديو
    ret,frame=cap.read()
    if ret == True:
        cv2.imshow('Vedio',frame)
        t= datetime.now()
        ts=t.strftime('%H%M%S')
#حفظ المشهد كصورة داخل الفولدر output مع اسم frame0.jpg، frame1.jpg، وهكذا.
        cv2.imwrite("./output/frame%s.jpg" % int(ts) ,frame)
        # زيادة العداد
        count = count + 1
#الانتظار لمدة 10 مللي ثانية بين الإطارات
#إذا تم الضغط على المفتاح "q"، يتم الخروج من الحلقة.

        if cv2.waitKey(10) & 0XFF == ord('q'):
            break
    else:
        break    
#اغلق عمليه التقاط الفيديو وتشغيله
cap.release()
#اغلق جميع النوافذ المفتوحه 
cv2.destroyAllWindows()
      
            
       