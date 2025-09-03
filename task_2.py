#2 იპოვე მომდევნო კვირის პირველი სამშაბათი, საწყისი თარიღი არის დღევანდელი დღე (ხელით არ გაწეროთ თარიღი)
from datetime import datetime, timedelta
today = datetime.today()

while today.strftime("%A") != "Tuesday":
    today += timedelta(days=1)

print(today)




