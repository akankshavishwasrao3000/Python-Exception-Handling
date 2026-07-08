class FailStudent(Exception):
    def __str__(self):
        return '\nException :Your Marks is Less Than 75 % , So You Fail In Exam.....'
    
class RusultMistack(Exception):
     def __str__(self):
         return '\n Exception : Something Mistack in Marks session , Please Check Again'    



class  StudentIDError(Exception):
    def __str__(self):
        return '\nException: Student ID must be numeric, not alphabetic.\nTry Again'
    
  

print("\n---------------12TH MARKS LIST-----------------")

stdname=input("\nEnter the Student Name : ")



try:
    stdid_input = input("Enter the Student ID: ")
    if not stdid_input.isdigit():
        raise StudentIDError()
    stdid = int(stdid_input)



    print("\n-------------Student subject Marks -------------------")
    sci=int(input("\nEnter the Student science Mark % : "))  
    math=int(input("\nEnter the Student Maths Mark  % : "))  
    che=int(input("\nEnter the Student Chemistry Mark  % : "))  
    bio=int(input("\nEnter the Student  Biology  % : ")) 
    IT=int(input("\nEnter the Student  IT Mark  % : ")) 
    print("\n")
    print("\n------------------The Result is Below :-------------------")

    if sci<35:
         raise FailStudent()
    if sci>100:
        raise RusultMistack()
    
    if sci>=35 and sci<=100:
       print(f"\nStudent Science Mark is {sci}  ,This is Above 35 % , So Result is Pass .....") 

    if math<35:
        raise FailStudent()
    if math>100:
        raise RusultMistack()
    
    if math>=35 and math<=100:
       print(f"\nStudent Maths Mark is {math}  ,This is Above 35 % , So Result is Pass  .....") 

    if che<35:
        raise FailStudent()
    if che>100:
        raise RusultMistack()
    
    if che>=75 and che<=100:
       print(f"\nStudent Chemistry Mark is {che} ,This is Above 35 % , So Result is Pass .....") 

    if bio<35:
        raise FailStudent()
    if bio>100:
        raise RusultMistack()
    
    if bio>=35 and bio<=100:
       print(f"\nStudent Biology Mark is {bio} ,This is Above 35 % , So Result is Pass ......") 

    if IT<35:
        raise FailStudent()
    if IT>100:
        raise RusultMistack()
    
    if IT>=35 and IT<=100:
       print(f"\nStudent IT Mark is {IT} ,This is Above 35 % , So Result is Pass .....") 



except FailStudent as FS:
    print("Exam result is : ",FS)

except RusultMistack as RM:
    print("Exam result is : ",RM) 

except StudentIDError as ve:
    print("Exam result id Issue :", ve)
    exit()       





print("\n-----------------THANK YOU---------------------")       



