# Name: Cory Hart
# Assignment: Compound Interest
# Reflection: I liked being able to apply mathematics and use a formula in
#               the code to take user inputs and immediately give results.
#               I've always enjoyed math and physics compared to other subjects
#               like social studies. I think I'm just more of a problem solver/
#               formula person than a memorize facts person. 

#             I honestly found this program much easier to write than the last
#               assignment. I think it has a lot to do with how much I learned
#               doing the last asignment, this one felt pretty simple. I think the
#               hardest part of this assignment was how many variables there
#               were, and making sure I was using correct data types as well as
#               making sure the formula and the formatting were correct.

#             I had to use parentheses in the formula because Python follows
#               the order of operations. If I didn't use parentheses, the
#               formula would have been done out of order, giving incorrect results.
#               The biggest issues would have been the division and the exponents.
#               The "1" would have been added after the interest rate variable was divided by
#               the compound variable, and then that number would have had an exponent of the 
#               compound variable, and then would have done multiplication to the result rather
#               than multiplying the exponents together first. 

#             What I learned:
#               1. I learned how to convert a percentage to a decimal so it can be applied to
#                   formula and calculations done accurately.
#               2. I learned how to use different arithmetic functions and how to properly use
#                   parentheses so that a function is calculated correctly.
#               3. I learned how to use sep= to get rid of spaces between string literals and
#                   variables so the "$" would be right up against the dollar amount. 

# Title for the program
print("Compound Interest Calculator""\n")

# Ask user to input data for principal investment, 
f_principal_cjh = float(input("Enter the starting prinipal: "))

# interest rate percentage,
f_interest_percent_cjh = float(input("Enter the interest rate: "))

# number of years, or time periods, that the money will appreciate,
i_periods_cjh = int(input("How many years will the account earn interest? "))

# and number of times compounding occurs over period.
i_compound_cjh = int(input("How many times per year is the interest compounded? "))

# Convert interest rate percentage into decimal form
f_interest_rate_cjh = f_interest_percent_cjh / 100

# Calculate future value using the formula fv = pv(1+(r/m))^(m*t)
f_future_value_cjh = f_principal_cjh * (1 + (f_interest_rate_cjh /
                                             i_compound_cjh)) ** (i_compound_cjh * i_periods_cjh)

# Print the answer to the formula we just calculated, formatted to give $
# with no space, thousands separator and rounded to 2 decimal places
print("\n""Total amount at the end of ", i_periods_cjh, " years:\n$",
      format(f_future_value_cjh, ",.2f"),sep="")

# I added in another line to show how much interest will be earned in the given amount of time, so
# the user doesn't have to calculate it themselves. 
print("\n""Interest earned:\n$", format(f_future_value_cjh - f_principal_cjh, ",.2f"), sep="")


