'''
else Block :- 
      The else Block's code executes only if no exception is raise withhin the corresponding try block.

finally block :-
      This block always executes , Whether an error happens or not.
      Used to release resources (like closing a file , database , or connection)      

'''

num=10
num2=2

try:
    print("Hello")
    #result=num/num2
   # raise ZeroDivisionError()
    #print("result is :",result)


except:
    print("Hello exception")

else:
    print("Hello else")


finally:
    print("Hello finally")         


'''
Hello
Hello else
Hello finally
'''       


    