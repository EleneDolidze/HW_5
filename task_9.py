#9 იღბლიანი დაბადების დღე
# მოთამაშემ უნდა შეიყვანოს დაბადების თარიღი და თამაში დაითვლის რამდენი დღეა დარჩენილი შემდეგ დაბადების დღემდე

from datetime import date

y_month = int(input("Birth month (1-12): "))
y_day = int(input("Birth day (1-31): "))

today = date.today()
current_year = today.year

#თუ ამ წელსაა მომავალი დაბადების დღე
next_birthday = date(year = current_year, month = y_month, day = y_day)

#თუ უკვე იყო ამ წელს, შემდეგ წელზე გადავა
if next_birthday < today:
    next_birthday = date(year = current_year + 1, month = y_month, day = y_day)

days_until_next_birthday = (next_birthday - today).days

print(f"Your next birthday is on {next_birthday}.")
print(f"Days until your next birthday: {days_until_next_birthday} days.")