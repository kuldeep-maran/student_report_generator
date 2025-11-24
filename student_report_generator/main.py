print ("---------------------------------school/collage students  records manager-----------------------------------")
student_name = str(input('enter the student name :'))
roll= int ( input (' enter the roll number of the student '))
age = int(input('enter the age of the student :'))
DOB = input(' enter the date of birth of student ')
gardian  = str (input (' enter the name of gardian  :'))
total_fees = int (input (' enter the total amount of fees '))
paid_fees = int (input (' enter the total fees paid ' ))
balance_amount =total_fees - paid_fees 
english = int (input (' enter the english marks : '))
chemistry = int (input (' enter the chemistry marks :'))
physics = int (input (' enter the physics marks :'))
math = int ( input ( ' enter the mathematics marks :' ))
print ('--------------------------------------------students detail ----------------------------------------')
print ('NAME           :', student_name )
print ('ROLL NUMBER    : ' , roll)
print ('DATE OF BIRTH  :' , DOB)
print ('GARDIAN NAME   :' , gardian )
print (' ------------------------------------------students fees detail ------------------------------------')
from tabulate  import tabulate 
data =[[total_fees , paid_fees , balance_amount ]]
headers= ["TOTAL FEES ", "PAID FEES ", "BALANCE FEES "]
print (tabulate(data , headers = headers , tablefmt="grid"))
if balance_amount == 0 :
    print ('                                                                         fees status  :    paid ')
elif balance_amount >0 :
    print ('                                                                         fees status  :    not paid ')
else :
    print ('------ ERROR--------')
print ('-------------------------------------students acedemic detail -------------------------------------' )
t_marks = english + chemistry +physics +math
from tabulate import tabulate 
data = [[english, chemistry ,physics , math, t_marks ]]
headers = ["ENGLISH MARKS", "CHEMISTRY MARKS ", "PHYSICS MARKS ", "MATHEMATICS MARKS ", "TOTAL MARKS OBTAINED"]
print (tabulate (data , headers=headers, tablefmt="grid"))
print (" maximum marks in each subject  : 100 ")
if english >=25 and chemistry >= 25 and physics >= 25 and math >= 25 :
    print ('                                                                        result    :    pass' )
else : 
    print ('                                                                        result    :     fail')
percentage_ = (t_marks /400)*100
print ('                                                                  percentage obtained : ', percentage_ , '%' )
if percentage_>=90 :
    print ('                                                                            grade : A') 
elif percentage_>= 80 and percentage_<90:
    print ('                                                                            grade : B')
elif percentage_>= 65 and percentage_<80:
    print ('                                                                            grade : C')
elif percentage_>= 40 and percentage_< 65:
    print ('                                                                            grade : D')
else :
    print ('                                                                            grade : --')
from datetime import datetime
from zoneinfo import ZoneInfo
stamp = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%d-%m-%Y %H:%M:%S %Z")
report = f"Student Report Generated on: {stamp} "
print(report)





            
