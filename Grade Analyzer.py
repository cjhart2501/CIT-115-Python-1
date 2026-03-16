# Name: Cory Hart
# Assignment: Grade Analyzer
# Reflection:
#   One thing I liked about this assignment was that it felt like building a real program
#   that could actually calculate grades. It was interesting to combine user input,
#   calculations, and if statements to produce a final result. I aslo liked having
#   different conditions that produced different results.

#   One thing I struggled with was figuring out how to drop the lowest score. I had to
#   compare each test score with the others using if/elif/else statements to determine
#   which one was the smallest by checking each score against the others. Once I identified
#   the lowest score, I subtracted it from the total before calculating the average.

#   I used four if/elif statements to determine the lowest score, one if statement to check
#   for negative scores, one if/elif/else section to decide whether to drop the lowest score,
#   and another if/elif/else section to determine the letter grade

#   Three things I learned from this assignment are how to validate user input, how to compare
#   multiple numbers using if statements, and how to format output using f-strings. This is the
#   first assignment I used f-strings for after watching Prof. C's lectures. I find them to be
#   much more efficient than the traditional format. 

# Program Title
print ("Grade Analyzer\n")

# Prompt for the user's name
sNameCJH = input("Name of the person we are calculating the grades for: ")

#Prompt for 4 test scores (int for whole numbers only)
iScore1CJH = int(input("Enter test score 1: "))
iScore2CJH = int(input("Enter test score 2: "))
iScore3CJH = int(input("Enter test score 3: "))
iScore4CJH = int(input("Enter test score 4: "))

# Make sure none of the scores are less than 0. I changed the wording from the example
#   because the rubric contradicts itself. It says scores can't be less than 0, but
#   says to tell the user that scores must be greater than 0, leaving out 0 as a result. 
if iScore1CJH < 0 or iScore2CJH < 0 or iScore3CJH < 0 or iScore4CJH < 0:
                 print("\nTest score must be 0 or greater.")
                 exit()

# Ask user if they would like to drop the lowest score
sDropCJH = input("Drop the lowest score? (Y/N): ")

# Determine the lowest score
if iScore1CJH <= iScore2CJH and iScore1CJH <= iScore3CJH and iScore1CJH <= iScore4CJH:
                 iLowScoreCJH = iScore1CJH
elif iScore2CJH <= iScore1CJH and iScore2CJH <= iScore3CJH and iScore2CJH <= iScore4CJH:
                 iLowScoreCJH = iScore2CJH
elif iScore3CJH <= iScore1CJH and iScore3CJH <= iScore2CJH and iScore3CJH <= iScore4CJH:
                 iLowScoreCJH = iScore3CJH
else:
    iLowScoreCJH = iScore4CJH

# calculate sum of scores
iTotalCJH = iScore1CJH + iScore2CJH + iScore3CJH + iScore4CJH

# Validate input and calculate average based on either dropping lowest score or not
#   Float division automatically results in floats so no need to convert
if sDropCJH == "y" or sDropCJH == "Y":
    fAverageCJH = (iTotalCJH - iLowScoreCJH) / 3
elif sDropCJH == "n" or sDropCJH == "N":
    fAverageCJH = iTotalCJH / 4
else:
    print("\nInvalid input. Must enter Y for Yes or N for No.")
    exit()

# Determine which letter grade range the average falls within
if fAverageCJH >= 97:
    sGradeCJH = "A+"
elif fAverageCJH >= 94:
    sGradeCJH = "A"
elif fAverageCJH >= 90:
    sGradeCJH = "A-"
elif fAverageCJH >= 87:
    sGradeCJH = "B+"
elif fAverageCJH >= 84:
    sGradeCJH = "B"
elif fAverageCJH >= 80:
    sGradeCJH = "B-"
elif fAverageCJH >= 77:
    sGradeCJH = "C+"
elif fAverageCJH >= 74:
    sGradeCJH = "C"
elif fAverageCJH >= 70:
    sGradeCJH = "C-"
elif fAverageCJH >= 67:
    sGradeCJH = "D+"
elif fAverageCJH >= 64:
    sGradeCJH = "D"
elif fAverageCJH >= 60:
    sGradeCJH = "D-"
else:
    sGradeCJH = "F"

# Print score average and letter grade on screen for the user
print(f"\n{sNameCJH}'s test score average is: {fAverageCJH:.1f}")
print(f"{sNameCJH}'s letter grade for these tests is: {sGradeCJH}")
