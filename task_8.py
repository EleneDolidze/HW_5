#8 ორი მოთამაშე იწყებს "გარბენს". უნდა შეამოწმო რომელი დაასრულებს ნაკლებ დროში

from datetime import datetime, timedelta
import random

start = datetime.now()

player1 = start + timedelta(seconds=random.randint(5,20))
player2 = start + timedelta(seconds=random.randint(5,20))

# print("Player 1 finishes at:", player1.time())
# print("Player 2 finishes at:", player2.time())


if player1 < player2:
    print("Player 1 wins!")
elif player1 > player2:
    print("Player 2 wins!")
else:
    print("Draw!")
