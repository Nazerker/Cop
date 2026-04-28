num = 7
factorial = 1
if num < 0:
   print("Факториала для таких чисел не существыует")
elif num == 0:
   print("Факториал 0 это 1")
else:
   for i in range(1,num + 1):
       factorial = factorial*i
   print("Факториал",num,"это",factorial)
