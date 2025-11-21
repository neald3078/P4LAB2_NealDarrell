# Darrell Neal
# 20251121
# P4LAB2
# Multiplication Table Program

run_again = "yes"       

while run_again.lower() == "yes":
    num = int(input("Enter an integer: "))

    if num < 0:
        print("Cannot accept negative values.")
    else:
        print(f"Multiplication table for {num}:")
        for i in range(1, 13):      # for loop required
            print(f"{num} x {i} = {num * i}")

    run_again = input("Would you like to run the program again? (yes/no): ")

print("Program ended.")