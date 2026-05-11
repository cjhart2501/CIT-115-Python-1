# Name: Cory Hart
# Code Name: Sales Statistics Program

# Reflection Questions:

# 1. What did you like about this assignment?
#       I liked seeing how lists can hold a bunch of values
#       and then use functions to calculate different results.

# 2. What did you struggle with?
#       I had the most trouble with input validation and
#       figuring out the median without using statistics.

# 3. Explain what a list is and how it works.
#       A list stores multiple values in one variable.
#       Each item has a position called an index.

# 4. Give an example of how a list could be used in one
#   of your previous projects.
#       A list could be used in a grade calculator to store
#       test scores and assignment grades before calculating
#       the final average.


def main():

    # List that stores all property values
    lstSalesPricesCJH = []

    # Keep asking until user is done entering values
    while True:

        fSalesPriceCJH = getFloatInput(
            "Enter property sales value: "
        )

        lstSalesPricesCJH.append(fSalesPriceCJH)

        # Ask user if they want to keep going
        while True:

            strAgainCJH = input(
                "Enter another value Y or N: "
            ).strip().upper()

            if strAgainCJH == "Y":
                break

            elif strAgainCJH == "N":
                break

            else:
                print("Error: Please enter Y or N.")

        if strAgainCJH == "N":
            break

    # Put list in order for median and display
    lstSalesPricesCJH.sort()

    # Calculations
    fMinimumCJH = min(lstSalesPricesCJH)
    fMaximumCJH = max(lstSalesPricesCJH)
    fTotalCJH = sum(lstSalesPricesCJH)
    fAverageCJH = fTotalCJH / len(lstSalesPricesCJH)
    fMedianCJH = getMedian(lstSalesPricesCJH)
    fCommissionCJH = fTotalCJH * 0.03

    # Output
    print()
    print("Property Sales Values")
    print("----------------------")

    for iIndexCJH, fValueCJH in enumerate(lstSalesPricesCJH, start=1):

        print(
            f"Property {iIndexCJH}: "
            f"{'$' + format(fValueCJH, ',.2f'):>15}"
        )

    print()

# I played around with the formatting here until I got results that I thought looked good. 
    print(f"{'Minimum:':15} {'$' + format(fMinimumCJH, ',.2f'):>15}")
    print(f"{'Maximum:':15} {'$' + format(fMaximumCJH, ',.2f'):>15}")
    print(f"{'Total:':15} {'$' + format(fTotalCJH, ',.2f'):>15}")
    print(f"{'Average:':15} {'$' + format(fAverageCJH, ',.2f'):>15}")
    print(f"{'Median:':15} {'$' + format(fMedianCJH, ',.2f'):>15}")
    print(f"{'Commission:':15} {'$' + format(fCommissionCJH, ',.2f'):>15}")


def getFloatInput(strPromptCJH):

    # Keep looping until valid number is entered
    while True:

        try:

            fValueCJH = float(input(strPromptCJH))

            if fValueCJH <= 0:
                print(
                    "Error: Value must be positive and non-zero."
                )

            else:
                return fValueCJH

        except ValueError:
            print("Error: Please enter a numeric value.")


def getMedian(lstValuesCJH):

    iCountCJH = len(lstValuesCJH)

    iMiddleCJH = iCountCJH // 2

    # Odd amount of numbers
    if iCountCJH % 2 == 1:

        fMedianCJH = lstValuesCJH[iMiddleCJH]

    # Even amount of numbers
    else:

        fMedianCJH = (
            lstValuesCJH[iMiddleCJH - 1]
            + lstValuesCJH[iMiddleCJH]
        ) / 2

    return fMedianCJH


# Start program
main()
