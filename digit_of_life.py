# ask the user to enter the date
date=input("enter the your date in yyyyddmm or yyyymmdd: ")
#make sure if your date is of 8 digits
if len(date) !=8 or not date.isdigit():
    print("invalid information")
else:
    while len(date) > 1:
        sum = 0
        for digits in date:
            sum +=int(digits)
            print(date)
        date=str(sum)
        print("your digit of life is: "+date)

