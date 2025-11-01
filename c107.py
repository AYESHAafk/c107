string=input("enter any word of your own")
char=input("enter any character")
i=0
count=0

while i<len(string):
    
    if string[i]==char:
        
        count=count+1 
    i=i+1


print("the character ",char," repetes ",count," times in the word ",string)    

upper=int(input("enter the upper range: "))
lower=int(input("enter the lower range"))


for num in range (lower,upper+1):
 if num>1:
    for i in range (2,num):
       if (num%i)==0:
          break
    else:
       print(num)      
          

  