# num =eval(input('enter a number'))
#      if num>10:
#        print(f'{num} is greater than 10')
#      else:
#     #  print(f'{num} is less than 10')

# num = [-1,2,-3,4,5,-6,7,8,-9,10]
# p=[]
# n=[]
# for number in num:
#     if number>0:
#         p.append(num)
#     else:
#         n.append(num)
# print(number)

# number=[1,2,3,4,5,6,7,8,9,10]
# p=set()
# s=[]
# for num in number:
#     if num%2==0:
#       sq=num**2
#       p.add(sq)
#     else:
#         sq=num**3
#         s.append(num)
# print(p)
# print(s)
    
# student = {'samarth':90,'abhijeet':70,'akash':21,'snehal':91,'sanket':32,'ajinkya':33}    
# passed=[]
# failed=[]
# for name,marks in student.items():
#   if marks>40:
#       passed.append(name)
#   else:
#       failed.append(name)
# print(passed)    
# print(failed)


# emp = {'samarth':90000,'abhijeet':70000,'akash':21000,'snehal':91000,'sanket':32000,'ajinkya':33000}    
# for name,salary in emp.items():
#    if  salary<50000:
#        inc=salary*20/100
#        emp[name]=salary+inc
#    else:
#        inc=salary*10/100
#        emp[name]=salary+inc
# print(emp)       

# conditional statements is a control of flow , of all the statements


# num = eval(input("enter a num :"))
# if num>0:
#     print("num is a positive number")
# elif num<0:
#     print("num is negative number")
    
# else:
#     print("num is zero")     


# Marks = eval(input("enter a marks :"))
# if Marks>=90:
#      print(" the grade is A+")
# elif Marks>=80 or Marks<90:
#     print("the grade is A")
# elif Marks>=70 or Marks<80:
#     print("the grade is B+")
# elif Marks>=60 or Marks<70:
#     print("the grade is B")        
# else:
#     print("the grade is C")    
# print("THANK YOU!")    

# cal1 =(input ("Enter a num1 :"))
# opr =(input("Enter a oprater :"))
# cal2 =(input("Enter a num2 :"))
# if opr=='+':
#      print(cal1+cal2)
# elif opr=='-':   
#      print(cal1-cal2)
# elif opr=='*':     
#      print(cal1*cal2)
# elif opr=='/':    
#      print(cal1%cal2)
# else:
#     print("invalid oprater...")     

# emp ={'abhijeet':60000,'rushikesh':30000,'sonal':70000,'pranjali':90000,'yash':40000,'uttam':80000,'nirav':20000,'akash':100000}
# for name,sal in emp.items():
#     if sal<=350000:
#         inc=sal*20/100
#         new_sala=sal+inc
#         emp[name]=new_sala
#     elif sal<=50000:
#         inc=sal*15/100
#         new_sala=sal+inc
#         emp[name]=new_sala   
#     elif sal<=850000:
#         inc=sal*10/100
#         new_sala=sal+inc
#         emp[name]=new_sala 
#     elif sal<=850000:
#         inc=sal*5/100
#         new_sala=sal+inc
#         emp[name]=new_sala   
# print(emp)        

# name =input('enter something :')
# if name:
#     print("ok")
# else:
#     print("not ok")    

# palindrome
word = input("enter a word :")
rev_word =''
for char in word:
    rev_word= char + rev_word
if word==rev_word:
    print(f'{word} is a palindrome')
else:
    print(f'{word} is not a palindrome')