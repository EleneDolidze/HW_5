#10 საცავი - ჯუნიორ ჰაკერი :)
import itertools
import random
from itertools import product, repeat  #ეს იმისთვის რომ ყველა კომბინაცია ვნახოთ მათ შორის ერთნაირი გამეორებული ციფრებით

password = [random.randint(1,6) for i in range(4)]
print("Computer has generated a password.")
print(password)

numbers = [1,2,3,4,5,6]
all_combinations = itertools.product(numbers, repeat = 4)  #ქმნის tuple-ად

for guess in all_combinations:
    print("Trying password:", guess)
    if list(guess) == password:
        print("Password correct! Safe is unlocked:", guess)
        break
