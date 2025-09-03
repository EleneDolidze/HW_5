#1 მოცემულია სიტყვა "ABCD". დაბეჭდე ყველა შესაძლო ვარიანტი და **დაითვალე** რამდენია სულ რაოდენობრივად (უნდა დააბრუნო რიცხვი)

from itertools import permutations
word = "ABCD"

one_letter = list(permutations(word,4))
print(len(one_letter))