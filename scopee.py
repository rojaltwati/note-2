
counter = 10  

def modify_variable():
    global counter  
    local_var = 5  
    print("Inside function - Local variable:", local_var)
    print("Inside function - Global variable before change:", counter)
    
  
    counter = counter + 20
    print("Inside function - Global variable after change:", counter)


print("Initial Global variable (outside function):", counter)
modify_variable()
print("Final Global variable (outside function):", counter)