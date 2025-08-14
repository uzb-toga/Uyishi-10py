#Birinchi

for oyoq in range (1,21,1):
    print(oyoq)
    if oyoq==15:
     break

#ikki

for name in range(5):
   name= int(input (f" {name+1}soni krit:"))
   if name >0:
      print(name)
   else: 
    continue
   
   #Uchinchi

hi=input("Matnni kriting:")
undosh="qwrtypsdfghjklzxcvbnmQWRTYPSDFGHJKLZXCVBNM"
for qol in hi:
  if qol in undosh:
    print (qol)
  else:
    continue  



# Tortinchi 

a=int(input("Son kiriting: "))
for oyoq in range(a, -1,-1):
    if oyoq % 7 == 0:
        print(oyoq)
        break


#Beshinchi

a=[1,3,1,2,7,4,34,-0,-888,-786,6756,-9345,]
for oyoq in a:
    if oyoq>0:
        print(oyoq)
    else:
        continue