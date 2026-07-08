

#exception means they happens in runtime....

print("Enter the any two numbers : ")

try:
    num1=int(input())
    num2=int(input())
    print("Hello")
    result=num1/num2
    print("result is ",result)
except ZeroDivisionError:      #This block is triggered when the second input (num2) is zero, causing a division by zero error.
    print("Can't div by Zero")

except:
    print("some exception here")  



'''
Output:

Enter the any two numbers : 
Hello
454
45
result is  10.08888888888888 

'''

'''
Output:

Enter the any two numbers : 
40
g
some exception here    //not showing error messeage because we using exception handeling......

'''

'''
Output:
Enter the any two numbers : 
10
0
Hello
Can't div by Zero  //not showing error messeage because we using exception handeling......

'''