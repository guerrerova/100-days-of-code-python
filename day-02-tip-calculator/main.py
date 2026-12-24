print("Welcome to the tip calculator!")

total_amount = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10, 12 or 15? "))
people = int(input("How many people to split the bill? "))

total_with_tip = total_amount * (1 + tip / 100)
total_per_person = total_with_tip / people

print(f"Each person should pay: ${total_per_person:.2f}")