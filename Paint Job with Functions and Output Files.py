# Name: Cory Hart
# Assignment: Paint Estimator

# Reflection:
# I liked that this assignment helped me get more comfortable using functions and organizing code.
# It made me think more about how to break a program into smaller pieces instead of trying to do
# everything in one place.
#
# What I struggled with the most was understanding how to pass values between functions and knowing
# what each function should return. It took a bit to get used to how everything connects, but once I
# figured it out it started to make more sense.
#
# A function is a block of code that is designed to do a specific task. You define it using def,
# give it parameters if it needs input, and then call it later in the program. When you call the
# function, it runs the code inside and can return a value back to where it was called.
#
# Two reasons you should use functions are:
# 1. They make your code easier to read and understand by breaking it into smaller sections.
# 2. They let you reuse code instead of rewriting the same logic multiple times.

# This program calculates the total cost of a paint job.
# It collects user input, validates it, performs calculations using functions,
# displays the results, and saves the results to a file.

# I started with importing the math module so I can use math.ceil() to
#  round gallons up to the next whole number.
import math

# Define function getFloatInput. Prompts the user for input, ensure value
#  is numeric and greater than 0.
def getFloatInput(sPromptCJH):

# Loop until a valid input is returned
    while True:
        try:
            fValueCJH = float(input(sPromptCJH))
            if fValueCJH <= 0:
                print("Error: Number entered must be greater than 0.")
            else:
                return fValueCJH
        except ValueError:
            print("Error: Enter a valid numeric value.")

# Adding in string validation, more explanation later in input collection.
# loops until user enters non-empty string
def getStringInput(sPromptCJH):
    while True:
        sValueCJH = input(sPromptCJH)
        if sValueCJH == "":
            print("Error: Input cannot be blank.")
        else:
            return sValueCJH
        

# Define function getGallonsOfPaint to calculate how many galons of paint are
#  needed. Gallons = square ft / feet per gallon. Result must be rounded up.
def getGallonsOfPaint(fSquareFtCJH, fFtPerGallonCJH):
    iGallonsCJH = math.ceil(fSquareFtCJH / fFtPerGallonCJH)
    return iGallonsCJH

#Define function getLaborHours to calculate total labor hours required.
#  Labor hours = hrs per gallon * total gallons.
def getLaborHrs(fLaborHrsPerGallonCJH, iGallonsCJH):
    fLaborHrsCJH = fLaborHrsPerGallonCJH * iGallonsCJH
    return fLaborHrsCJH

# Definw labor costs to calculate total cost of labor. labor cost = labor hours * cost per hour
def getLaborCost(fLaborHrsCJH, fLaborFeePerHourCJH):
    fLaborCostCJH = fLaborHrsCJH * fLaborFeePerHourCJH
    return fLaborCostCJH

# define getPaintCost to calculate cost of paint. Paint cost = gallons * Price per gallon
def getPaintCost(iGallonsCJH, fPaintPriceCJH):
    fPaintCostCJH = iGallonsCJH * fPaintPriceCJH
    return fPaintCostCJH

# Define function getSales Tax to determin tax rate based on state, use conditional
#  statements to match state abreviations. return tax rate as a decimal.
def getSalesTax(sStateCJH):
    # using .upper() to convert user input to caps
    sStateCJH = sStateCJH.upper()

    if sStateCJH == "CT":
        fTaxRateCJH = .06
    elif sStateCJH == "MA":
        fTaxRateCJH = .0625
    elif sStateCJH == "ME":
        fTaxRateCJH = .085
    elif sStateCJH == "NH":
        fTaxRateCJH = .0
    elif sStateCJH == "RI":
        fTaxRateCJH = .07
    elif sStateCJH == "VT":
        fTaxRateCJH = .06
    else:
        fTaxRateCJH = .0
    return fTaxRateCJH

# define showCostEstimate to display the results and write them to a file named using customers last name
def showCostEstimate(
    sLastNameCJH,
    iGallonsCJH,
    fLaborHrsCJH,
    fPaintCostCJH,
    fLaborCostCJH,
    fTaxCJH,
    fTotalCostCJH
):
    #create file name using last name
    sFileNameCJH = sLastNameCJH + "_PaintJobOutput.txt"

#Build string output
    sOutputCJH = (
        f"{'Gallons of paint:':<25} {iGallonsCJH:>10}\n"
        f"{'Hours of Labor:':<25} {fLaborHrsCJH:>10.1f}\n"
        f"{'Paint charges:':<25} ${fPaintCostCJH:>9.2f}\n"
        f"{'Labor charges:':<25} ${fLaborCostCJH:>9.2f}\n"
        f"{'Tax:':<25} ${fTaxCJH:>9.2f}\n"
        "------------------------------------\n"
        f"{'Total cost:':<25} ${fTotalCostCJH:>9.2f}\n"
    )
    
    #print results to screen
    print()
    print(sOutputCJH, end="")
    
    # open file for writing
    outfileCJH = open(sFileNameCJH, "w")

    # write output to file
    outfileCJH.write(sOutputCJH)

    # close file
    outfileCJH.close()

    #notify user file has been created
    print(f"\nFile: {sFileNameCJH} was created.")

# define Main function, which gathers inputs, calls calcultion functions, and
#  sends results to output function
def main():
    #collect user inputs
    fSquareFtCJH = getFloatInput("Enter wall space in square feet: ")
    fPaintPriceCJH = getFloatInput("Enter paint price per gallon: ")
    fFtPerGallonCJH = getFloatInput("Enter feet per gallon: ")
    fLaborHrsPerGallonCJH = getFloatInput("Enter labor hours per gallon: ")
    fLaborChargePerHrCJH = getFloatInput("Enter labor charge per hour: ")
    sStateCJH = getStringInput("State job is in: ")
    sLastNameCJH = getStringInput("Customer's last name: ")
                               
# I added in these validations because when checking my code, I accidentally
#  hit the enter key without typing anything. I want to give the user the chance
#  to type something if they make that mistake. It matters more for State because
#  it affects the tax amount. One thing I saw in chapter 6 of the textbook was
#  using .rstrip to remove spaces, which made me want to use .strip here to remove
#  accidental spaces, but that technically isn't covered until chapter 8, so I
#  decided to leave it out. I initially did it with individual while loops, but since
#  this is a function assignment, I changed it to use a function just like the float
#  input. I'm leaving the original in here so you can see my thought process.

# ***************************************************
    """
    while True:
        sStateCJH = input("State job is in: ")
        if sStateCJH == "":
            print("Error: Input cannot be blank.")
        else:
            break
    while True:
        sLastNameCJH = input("Customer Last Name: ")
        if sLastNameCJH == "":
            print("Error: Input cannot be blank.")
        else:
            break
    """
#****************************************************
    
    # perform calculations by calling functions
    iGallonsCJH = getGallonsOfPaint(fSquareFtCJH, fFtPerGallonCJH)
    fLaborHrsCJH = getLaborHrs(fLaborHrsPerGallonCJH, iGallonsCJH)
    fPaintCostCJH = getPaintCost(iGallonsCJH, fPaintPriceCJH)
    fLaborCostCJH = getLaborCost(fLaborHrsCJH, fLaborChargePerHrCJH)

    #calculate tax
    fTaxRateCJH = getSalesTax(sStateCJH)
    fTaxCJH = (fPaintCostCJH + fLaborCostCJH) *fTaxRateCJH

    # calculate total cost
    fTotalCostCJH = fPaintCostCJH + fLaborCostCJH + fTaxCJH

    showCostEstimate(
        sLastNameCJH,
        iGallonsCJH,
        fLaborHrsCJH,
        fPaintCostCJH,
        fLaborCostCJH,
        fTaxCJH,
        fTotalCostCJH
    )

    #Start the program
main()
               
    
