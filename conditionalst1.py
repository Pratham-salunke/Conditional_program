# num = int (input("enter number :"))
# if num>0:
#     print("number is positive number")
# print("thank you !")    

# num =eval (input ("Enter a number :"))
# print("num is Gt 10")

# num =eval (input ("Enter a number :"))

# num = [-1,-2,-3,-4,-5,6,-7,8,-9,10]
# for number in num:
#     if number<0:
#         print(number)
        
# num = [-1,-2,-3,-4,-5,6,-7,8,-9,10]    

# stud = ['kunal','pavan','karan','vijay','akash','arun','kiran','ajay','sujay'] 
# for name in stud:
#     # if name.endswith('jay'):
#         if name[-3:]=='jay':
#         #  print(name)
        
        
stud = {'kunal':89,'pavan':32,'karan':21,'vijay':80,'akash':75}       
passed=[]
for name,marks in stud.items():
    if marks>40:
     passed.append(name)
    print(passed)
    
# stud = {'kunal':89,'pavan':32,'karan':21,'vijay':80,'akash':75}   
# failed=[]
# for name,marks in stud.items():
#     if marks<35
#     print(name)    

stud = {'kunal':89000,'pavan':32000,'karan':21000,'vijay':80000,'akash':75000}
for name,salary in stud.items():
   if salary<50000:
     inc=salary*20/100
     emp=stud=[name],salary+inc
     print(emp)
     
print("thank you")
     
  
         
