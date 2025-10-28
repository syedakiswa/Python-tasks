try:
    age = int(input("Enter Your age: "))
    if age < 0 :
        raise ValueError("Age is cannot be negative")
    elif age > 18:
        print("You underage for vote")
    
    else:
        print("You are eligible ")

except ValueError as e:
    print("Error:", e)


try:
    num1 = int(input("Enter Your First Number: "));
    num2 = int(input("Enter Your Second Number: "));
    result = num1 / num2
    print("The result is ", result)
except ZeroDivisionError:
    print("Your cannot divide by zero")

except ValueError:
    print("Please enter a Valid number")


try:
    num = int(input("Enter your number: "))
    if num < 0:
        raise ValueError("Negative Number is no allowed")
        
    print("You entered is ", num)

except ValueError as e:
    print("Error:", e)



try:
    age = int(input("Enter Your age: "))

    if age <= 0 :
        raise ValueError("Please enter valid age")

    elif age < 18:
       print("You are underage")
    
    elif age >= 18:
       print("You are eligible ")

except ValueError as e:
    print("Error: ", e)

finally:
    print("Thankyou for entering your age")



try:
    password = input("Enter password: ")

    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters long")
    elif len(password) > 10:
        raise ValueError("Password should not be longer than 10 characters.")

    print("Password accepted!")
except ValueError as e:
    print("Error:", e)

finally:
    print("Password check Completed")


try:
    numbers = int(input("Enter Your number: "))

    if numbers % 2 == 0 :
        print("This is an even number: ", numbers)
    
    elif numbers % 2 != 0:
        raise ValueError("Odd number are not allowed")
    
except ValueError as e:
    print("Error: ", e)

finally:
    print("Thankyou for you interest")

try:
    numbers = int(input("Enter Your number: "))

    if numbers > 0 :
        print("The positive number")
    
    elif numbers < 0:
        raise ValueError("Negative Number are not allowed here...")
except ValueError as e:
    print("Error: ", e)
    

finally:
    print("Thankyou for you interest")





try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter Second number: "))
    num3 = int(input("Enter Third number: "))
    
    if num1 >= num2 and num1 >= num3 :
        print("The largest number is ", num1)
    
    elif num2 >= num3 and num2 >= num3:
        print("The Largest Number is ", num2)
    
    else:
        print("The largest number is ", num3)

except ValueError:
    print("Error: Please enter Valid numbers")

finally:
    print("Thankyou for you interest")