
import random
import math
import datetime

# 1. Random Library
# Generates a random number between 1 and 100
random_number = random.randint(1, 100)

print("Random Number:", random_number)

# 2. Math Library
# Calculates the square root and power of a number
number = 25

square_root = math.sqrt(number)
power = math.pow(number, 2)

print("\nSquare Root of", number, ":", square_root)
print("Power of", number, ":", power)

# 3. Datetime Library
# Displays the current date and time
current_datetime = datetime.datetime.now()

print("\nCurrent Date and Time:", current_datetime)
print("Current Date:", current_datetime.date())
print("Current Time:", current_datetime.time())

