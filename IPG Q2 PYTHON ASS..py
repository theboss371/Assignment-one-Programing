try:
 score1 = float(input("Enter first test score: "))
 score2 = float(input("Enter second test score: "))
 score3 = float(input("Enter third test score: "))

 average = (score1 + score2 + score3) / 3

 print("\n--- Results ---")
 print("Score 1:", score1)
 print("Score 2:", score2)
 print("Score 3:", score3)
 print("Average:", average)


except ValueError:
 print("Invalid input! Please enter numbers only.")
