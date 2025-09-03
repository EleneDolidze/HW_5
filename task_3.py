#3
import calendar

myinput = int(input("Enter a number: "))

if calendar.isleap(myinput):
    print(f"{myinput} წელი ნაკიანია!")
else:
    print(f"{myinput} წელი არ არის ნაკიანი.")