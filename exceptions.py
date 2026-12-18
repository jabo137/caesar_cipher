try:
    x=int(input("enter the first number: "))
    y=int(input("enter the second number: "))
    z=x%y
    print("z")
except ValueError:
    print("please enter an integer value")
except ZeroDivisionError:
    print("the number is not divisible by 0")
except:
    print("data is invalid")

print("the end")

