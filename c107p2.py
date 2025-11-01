#Input a number

num = int(input("Enter the number : "))

t = num

numLen = 0

#iterate the loop

while t>0:

 numLen = numLen+1

 t = int(t/10)

if numLen>=4:
 numLen= int(numLen/2)
 chk=0
 while num>0:
  rem=num%10
  if chk==(numLen-1):
   midone=rem
  elif chk==numLen:
   midtwo=rem
  num=int(num/10)
  chk=chk+1

 print(midone*midtwo)
