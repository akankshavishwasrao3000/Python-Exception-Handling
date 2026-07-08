lst=[10,20,30,40]
num=10

result=0

try:
    print("hello")
    
    result=num/lst[3]
    print("result is : ", result)
except ZeroDivisionError:
    print("can't div by zero")
except IndexError:
    print("index  out of reang ") #if you type lst[8] ...but it's out of range that time except handlling is error......
except:
    print("some  exception......")

print("Thank you.............")        