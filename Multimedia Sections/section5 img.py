# Color Image
# عمل متغير علشان احد فيه مسار الصوره  
path=r'c:\Users\shourk\Desktop\python\pexels-photo-2067560.jpg'
import cv2 
# imread بتاخد منى اتنين برامتر واحد لمسار الصوره والتانى تدرجات الالوان 
img = cv2.imread(path,cv2.IMREAD_COLOR)

# imshow بتاخد نى اتنين برامتر واحد للعنوان بتاع الصوره والتانى بتاخدالصوره اللى هتتعرض

cv2.imshow('Orginal Image', img)

# علشان لمااعمل رن  للكود الصوره متظهرش وتقفل بسرعه 
# بتاخد منى برامتر واحد ادته قيمه 0 يعنى لوقت غير محدد 
# لو عاوزه اديله وقت معين الثانيه بتعادل 1000 
cv2.waitKey(0)
cv2.destroyAllWindows()

#**************************************************************************

# Grayscal  Image
# عمل متغير علشان احد فيه مسار الصوره  
path=r'c:\Users\shourk\Desktop\python\pexels-photo-2067560.jpg'
import cv2
# imread بتاخد منى اتنين برامتر واحد لمسار الصوره والتانى تدرجات الالوان 
img = cv2.imread(path,cv2.IMREAD_GRAYSCALE)

# imshow بتاخد نى اتنين برامتر واحد للعنوان بتاع الصوره والتانى بتاخدالصوره اللى هتتعرض

cv2.imshow('Orginal Image', img)

# علشان لمااعمل رن  للكود الصوره متظهرش وتقفل بسرعه 
# بتاخد منى برامتر واحد ادته قيمه 0 يعنى لوقت غير محدد 
# لو عاوزه اديله وقت معين الثانيه بتعادل 1000 
cv2.waitKey(0)
cv2.destroyAllWindows()

#**************************************************************************

# لعرض ابعاد المصفوفه 
# ابعاد المصفوفه COLOR 
path=r'c:\Users\shourk\Desktop\python\pexels-photo-2067560.jpg'
import cv2
img = cv2.imread(path,cv2.IMREAD_COLOR)
# imread== pixelsبترجعلى مصفوفه من الارقام بتاخد الصوره وتحولها لمجموعه من
cv2.imshow('Orginal Image', img)
print(img.shape)
cv2.waitKey(0)
cv2.destroyAllWindows()

#*************************
#الطريقه التانيه
path=r'c:\Users\shourk\Desktop\python\pexels-photo-2067560.jpg'
import cv2
print(cv2.imread(path,cv2.IMREAD_COLOR).shape)
cv2.waitKey(0)
cv2.destroyAllWindows()

#**************************************************************************

# ابعاد المصفوفه GrayScal 
path=r'c:\Users\shourk\Desktop\python\pexels-photo-2067560.jpg'
import cv2
img = cv2.imread(path,cv2.IMREAD_GRAYSCALE)
cv2.imshow('Orginal Image', img)
print(img.shape)
cv2.waitKey(0)
cv2.destroyAllWindows()

#*************************
#الطريقه التانيه
path=r'c:\Users\shourk\Desktop\python\pexels-photo-2067560.jpg'
import cv2
print(cv2.imread(path,cv2.IMREAD_GRAYSCALE).shape)
cv2.waitKey(0)
cv2.destroyAllWindows()

#**************************************************************************

# علشان اطبع المصفوفه كلها مش ابعادها بس 
path=r'c:\Users\shourk\Desktop\python\pexels-photo-2067560.jpg'
import cv2
# print(cv2.imread(path,cv2.IMREAD_COLOR))
print(cv2.imread(path,cv2.IMREAD_GRAYSCALE))

cv2.waitKey(0)
cv2.destroyAllWindows()
 
#**************************************************************************

# علشان اطبع نص مثلا واقول ان دى ابعاد المصفوفه 
  
path=r'c:\Users\shourk\Desktop\python\pexels-photo-2067560.jpg'
import cv2
img=cv2.imread(path,cv2.IMREAD_COLOR)
print("color image Shape",img.shape)
print("GrayScal image",cv2.imread(path,cv2.IMREAD_GRAYSCALE).shape)
cv2.waitKey(0)
cv2.destroyAllWindows()

#**************************************************************************

# علشان اعرف قيمه اول pixel بالنسبه للصوره الملونه والرماديه

path=r'c:\Users\shourk\Desktop\python\pexels-photo-2067560.jpg'
import cv2
# عرض كل قيماالالوان ف اول بيكسل فى الصوره 
print("first pixel in color image",cv2.imread(path,cv2.IMREAD_COLOR)[0,0,:])

#  عرض اول قيمه فقط اللون الاحمر فى اول بيكسل
print("first pixel in color image",cv2.imread(path,cv2.IMREAD_COLOR)[0,0,0])

# عرض تانى قيمه اللون الاخضر فى اول بيكسل 
print("first pixel in color image",cv2.imread(path,cv2.IMREAD_COLOR)[0,0,1])

# عرض قيمه لونين اللون الحمر واللون الازرق فى اول بيكسل 
print("first pixel in color image",cv2.imread(path,cv2.IMREAD_COLOR)[0,0,[0,2]])

# عرض اول بيكسل فى الصوره الرماديه 
print("first pixel in grayscal image",cv2.imread(path,cv2.IMREAD_GRAYSCALE)[0,0])

cv2.waitKey(0)
cv2.destroyAllWindows()

#**************************************************************************

import cv2
# استيراد مكتبة Matplotlib: هذه المكتبة تُستخدم لعرض الرسوم البيانية والصور
from matplotlib import pyplot as plt

path=r'c:\Users\shourk\Desktop\python\pexels-photo-2067560.jpg'

img=cv2.imread(path,cv2.IMREAD_COLOR)

#تقسيم الصورة إلى قنوات الألوان: 
#قوم هذه الدالة بتقسيم الصورة إلى ثلاث قنوات
#الأزرق (B)، الأخضر (G)، والأحمر (R). يتم تخزين كل قناة في متغير منفصل.
b,g,r=cv2.split(img)

#تقوم هذه الدالة بإعادة دمج القنوات الثلاثة (R، G، B) في صورة واحدة
#ولكن بترتيب القنوات ليصبح (R، G، B) بدلاً من (B، G، R)، لأن OpenCV تستخدم ترتيب BGR بشكل افتراضي.
img=cv2.merge([r,g,b])


#puttext بيتم استخدامها لعرض نص على صوره 
#img: الصوره اللى هكتب عليها النص 
#Hello: النص المراد كتابته 
#(10,300):احداثيات (x,y) للكتابه من الزاويه اليسري العليا 
#0:نوع الخط استخدام الخط الافتراضى
#4: حجم النص
#(205, 25, 215): لون النص RGB 
#5:سمك الخط
cv2.putText(img,"Hello ",(10,100),0,2,(240,125,15),5)

#عرض الصورة باستخدام Matplotlib: تقوم هذه الدالة بعرض الصورة المعدلة (التي تحتوي على النص)
plt.imshow(img)
#إظهار النافذة: تقوم هذه الدالة بفتح نافذة جديدة تعرض الصورة
plt.show()
 