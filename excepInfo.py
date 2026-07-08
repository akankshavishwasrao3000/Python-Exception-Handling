'''
-Exception is runtime error
-Exception Hndelling is use to avoid abnormal termination (Abnormal termination in Python refers to a program ending its execution prematurely and unexpectedly, rather than reaching its intended completion or exiting gracefully. This typically occurs due to unhandled errors or exceptions that disrupt the normal flow of the program.)

-we can handle this exception  ussing followinng keywords:

1) try: 
     try block is monitor the code, that might raise an exception. if exception occurs the code immediately jumps to the corresponding except block.

2)except block :
       This block immediately follows a try block and contains the code to handle a specific exception or a general exception if one occurs within the try block. Multiple except blocks can be used to handle different types of exceptions.

3)finally:
     This optional block always executes, regardless of whether an exception occurred in the try block or was handled by an except block. It is typically used for cleanup operations, such as closing files or releasing resources. 

4)raise:
    This keyword explicitly raises an exception. It can be used to signal an error condition or re-raise an already caught exception.
'''