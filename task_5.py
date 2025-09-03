#5 შექმენი ყველა 3-ელემენტიანი კომბინაცია სიიდან \[1,2,3,4,5] (itertools-ის გამოყენებით)

our_list = [1, 2, 3, 4, 5]

from itertools import combinations

result = list(combinations(our_list, 3))
print(result)
