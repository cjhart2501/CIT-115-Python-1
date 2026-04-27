# Name: Cory Hart
# Assignment: Compound Interest Loops

# Title for the program
print("Compound Interest Calculator v2.0""\n")

# Get valid deposit amount (numeric and greater than 0)
fDepositCJH = -1
while fDepositCJH <= 0:
    try:
       fDepositCJH = float(input("Enter the deposit amount: "))
       if fDepositCJH <= 0:
           print("Error: Deposit must be greater than 0.")
    except ValueError:
        print("Error: Deposit must be a positive numeric value.")

# Get valid Interest Rate Percentage (numeric and greater than 0)
fInterestRateCJH = -1
while fInterestRateCJH <= 0:
    try:
       fInterestRateCJH = float(input("Enter the interest rate percentage: "))
       if fInterestRateCJH  <= 0:
           print("Error: Interest rate percentage must be greater than 0.")
    except ValueError:
        print("Error: Interest rate percentage must be a positive numeric value.")

# Get valid number of months (whole number greater than 0)
iMonthsCJH = -1
while iMonthsCJH <= 0:
    try:
       iMonthsCJH = int(input("Enter the number of months: "))
       if iMonthsCJH <= 0:
           print("Error: Number of months must be greater than 0.")
    except ValueError:
        print("Error: Number of months must be a positive numeric value.")

# Get valid goal amount (can be 0, but cannot be negative)
fGoalCJH = -1
while fGoalCJH < 0:
    try:
       fGoalCJH = float(input("Enter goal amount: "))
       if fGoalCJH < 0:
           print("Error: Goal amount cannot be negative.")
    except ValueError:
        print("Error: Goal amount must be a positive numeric value.")

# Convert interest rate percentage to decimal
# Calculate monthly interest rate
fMonthlyInterestRateCJH = (fInterestRateCJH / 100) / 12

# Set starting balance equal to the original deposit
# This will variable will change as interest is added each month
fBalanceCJH = fDepositCJH

# Display the monthly balance header
print("\nMonth\tAccount Balance\n--------------------------------")

# Calculate and display the compounded balance for each month based on user input
for iMonthCountCJH in range(1, iMonthsCJH + 1):
    fInterestCJH = fBalanceCJH * fMonthlyInterestRateCJH
    fBalanceCJH = fBalanceCJH + fInterestCJH
    print(f"{iMonthCountCJH}\t${fBalanceCJH:,.2f}")

# determine how many months it will take to reach the goal amount
if fGoalCJH == 0:
    print ("\nMonths to reach the goal: 0.")
elif fDepositCJH >= fGoalCJH:
    print("\nYour starting deposit already meets or exceeds the goal.")
    print ("Months to reach the goal: 0.")
else:
# counter to track months it takes to reach goal
    iGoalMonthsCJH = 0
# start the goal balance at the original deposit amount
    fGoalBalanceCJH = fDepositCJH
# Keep compounding until the balance reaches or exceeds the goal 
    while fGoalBalanceCJH < fGoalCJH:
        fInterestCJH = fGoalBalanceCJH * fMonthlyInterestRateCJH
        fGoalBalanceCJH = fGoalBalanceCJH + fInterestCJH
        iGoalMonthsCJH = iGoalMonthsCJH + 1
# Conver total months to years (just for easier readability as month numbers get higher. ie 67 months = 5.58 years)
    fGoalYearsCJH = iGoalMonthsCJH/12
# Display the result to the user 
    print(f"\nIt will take {iGoalMonthsCJH:,} months({fGoalYearsCJH:,.2f} years) to reach a goal of ${fGoalCJH:,.2f}")
    
