#6 მიიღე ყველა კომბინაცია "XYZ"-ის სიმბოლოებით სიგრძე 1-დან 3-მდე

from itertools import combinations
word = "XYZ"

for i in range(1, 4):
    result = list(combinations(word,i))
    print(result)