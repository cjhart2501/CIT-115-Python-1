# Cory Hart
# Temperature Converter

# Reflection:
# I liked that this assignment helped me practice using if/elif/else statements
#   in a real situation instead of just simple examples. It was satisfying to see
#   the program take user input, make decisions based on that input, and produce
#   different results. I also liked working with math formulas and formatting the
#   output to look clean and readable.

# I struggled a bit with handling user input and setting up my if statements so
#   the program didn’t repeat itself.
#   Originally, I checked if the input was NOT F or C using !=, and then later
#   checked again using == for F or C, which was redundant. Realizing that this was
#   unnecessary helped me better understand how to structure my if/elif/else
#   statements more efficiently.

# An if/else statement checks the if condition, and if it is true, that block of
#   code runs. If it is false, the else statement runs. In an if/elif/else statement,
#   the if statement is treated the same, but before going straight to the else statement
#   if the if statement is false, the elif conditions are checked in order. The else
#   statement runs only if none of the previous conditions are true. 
#   I used an if/elif/else structure for this assignment because it allowed me
#   to handle converting either Fahrenheit or Celsius, as well as dealing
#   with invalid input in a clear and organized way.

# Share 3 things you learned on this assignment:
#   1. How to use if/elif/else statements to give user an output based on
#       multiple input options.
#   2. How to convert temperatures between Fahrenheit and Celsius using formulas.
#   3. How to avoid redundant conditions when checking user input.

# program title
print("Cory Hart's Temperature Converter\n")

# prompt user for temperature
f_temp_cjh = float(input("Enter a temperature: "))

# ask user for unit
s_unit_cjh = input("Is the temp 'F' for Fahrenheit or 'C' for Celsius? ")

# convert farenheit to celsius, making sure temp is under 212
if s_unit_cjh == "F" or s_unit_cjh == "f":
    if f_temp_cjh > 212:
        print("Temperature cannot be greater than 212")
    else:
        f_celsius_cjh = (5.0 / 9.0) * (f_temp_cjh - 32)
        print("The Celsius equivalent is:", format(f_celsius_cjh, ".1f"))

# convert celsius to fahrenheit, making sure temp is under 100
elif s_unit_cjh == "C" or s_unit_cjh == "c":
    if f_temp_cjh > 100:
        print("Temperature cannot be greater than 100")
    else:
        f_fahrenheit_cjh = ((9.0 / 5.0) * f_temp_cjh) + 32
        print("The Fahrenheit equivalent is:", format(f_fahrenheit_cjh, ".1f"))

# display message if user enters something other than F(f) or C(c)
else:
    print("You must enter 'F' for Fahrenheit or 'C' for Celsius")
