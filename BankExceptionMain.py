from BankException import*
accno=int(input("Enter the Account number : "))
custname = input("Enter customer name : ")

try:
    age=int(input("Enter the Customer Age : "))
    if age<18:
        raise InvalidAgeException()

    accbal=int(input("Enter the account Balance : "))
    if accbal<1000:
        raise InvalidBalException()

    
except InvalidAgeException as ex:
        print('User exception is ', ex)    
    
except InvalidBalException as ex:
    print('User exception is ',ex)
    
finally:    

   print("------------------Bank of India---------------------")   

#In any condition always Finally Block Always Display......            