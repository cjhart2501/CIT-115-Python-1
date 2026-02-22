# Name:       Cory Hart
# Assignment: Planetary Weights
#
# Reflection: I liked learning how to make my code look organized as well as giving the user organized results.
#             I took some extra time to go back and align more of my code, which actually helped me identify
#              some spelling errors before I even ran the code. 
#             I also like how the program interacts with the user to obtain a variable to use with the constants
#              provided in the program to calculate results.
#             I added a couple things that I thought would slightly improve the program using only what I've
#              learned so far. Those things are a title/introduction and input/output for unit of measurement
#              for the weights. I hope that's okay!
#
#             I think one thing I struggled with is keeping the program simple and doing everything one step at
#              a time. At first, I tried to do the calculations in a batch rather than one at a time, but
#              realized I didn't really know what I was doing and while I got some of it to work, I ran into
#              errors. I had to take a step back and think about what I've actually learned so far and do that
#              rather than trying to do it the way my brain thought of doing it without knowing how.
#             I also initially wanted to use camelCase, but with keeping the constants capitalized, I didn't
#              like using underscore for constants while not using it for anything else, so i changed everything
#              to snake_case. 
#             In the next paragraph I explain some difficulties I had with formatting results.
#
#             I used format to get the results to align in a column as well as round to only 2 decimal places.
#               I initially wanted them to align in a straight column starting with the first number (on the left).
#               I went back and looked at the example and saw that they were aligned on the right. I added spaces after
#               the planet names so the lengths would align, as I could not find how to format that in the textbook.
#               I am aware I can align in columns using < and > (as well as format the amount of space
#               the text uses if aligned to the left) while formatting but since I could not find it in the textbook,
#               I avoided using it.
#             However, I went back and watched Prof. C.'s video on how to do this in course content on Blackboard
#               (which I initially missed before starting this assignment) and was able to format it better, aligning the
#               text to the left and utilizing 10 spaces for the text and 10 for the weights.
#
#            Three things I learned
#            1. Named constants should be capitalized to make it clear that they are constants.
#            2. How to format so results show up in columns and are more easily readable to the user and using
#               the escape character \n to advance to the next line, leaving spaces in between intro, input,
#               and output.
#            3. Ask user for input and use that input to calculate results and give information back to the user using the print
#               function.



# Identify planet surface gravity factor constants:
MERCURY_GRAVITY_FACTOR = 0.38
VENUS_GRAVITY_FACTOR =   0.91
MOON_GRAVITY_FACTOR =    0.165
MARS_GRAVITY_FACTOR =    0.38
JUPITER_GRAVITY_FACTOR = 2.34
SATURN_GRAVITY_FACTOR =  0.93
URANUS_GRAVITY_FACTOR =  0.92
NEPTUNE_GRAVITY_FACTOR = 1.12
PLUTO_GRAVITY_FACTOR =   0.066

# I wanted to add an introduction to the program so it's clear what it's use is
print("Find out what you would weigh on the other planets in our Solar System!\n")

# Ask user to input name and weight. I added in an input for unit used because I wanted the results
#  to be clearly labeled rather than just giving a number. The example didn't have units,
#  but it feels wrong to not inlude units with a measurement.
s_name_cjh = input("Enter your name: ")
f_earth_weight_cjh = float(input("Enter your weight: "))
s_unit_cjh = input("Unit(lbs or kg): ")


# Calculate user's weight on each planet using the variable the user entered for Earth weight
#  and the constants identified in the program for each planet's gravity factor.
f_mercury_weight_cjh = f_earth_weight_cjh * MERCURY_GRAVITY_FACTOR
f_venus_weight_cjh   = f_earth_weight_cjh * VENUS_GRAVITY_FACTOR
f_moon_weight_cjh    = f_earth_weight_cjh * MOON_GRAVITY_FACTOR
f_mars_weight_cjh    = f_earth_weight_cjh * MARS_GRAVITY_FACTOR
f_jupiter_weight_cjh = f_earth_weight_cjh * JUPITER_GRAVITY_FACTOR
f_saturn_weight_cjh  = f_earth_weight_cjh * SATURN_GRAVITY_FACTOR
f_uranus_weight_cjh  = f_earth_weight_cjh * URANUS_GRAVITY_FACTOR
f_neptune_weight_cjh = f_earth_weight_cjh * NEPTUNE_GRAVITY_FACTOR
f_pluto_weight_cjh   = f_earth_weight_cjh * PLUTO_GRAVITY_FACTOR

# Print the results so the user can see the information
#  I initially used "," around s_name_cjh, but it created a space before the name
#  so I tried "+" which resulted in no space.
print("\n" + s_name_cjh + ", here are the results for what you\nwould weigh on our Solar System\'s planets:\n")
print("{:10}".format("Mercury:"),format(f_mercury_weight_cjh,"10.2f"),s_unit_cjh)
print("{:10}".format("Venus:"),format(f_venus_weight_cjh,"10.2f"),s_unit_cjh)
print("{:10}".format("Moon:"),format(f_moon_weight_cjh,"10.2f"),s_unit_cjh)
print("{:10}".format("Mars:"),format(f_mars_weight_cjh,"10.2f"),s_unit_cjh)
print("{:10}".format("Jupiter:"),format(f_jupiter_weight_cjh,"10.2f"),s_unit_cjh)
print("{:10}".format("Saturn:"),format(f_saturn_weight_cjh,"10.2f"),s_unit_cjh)
print("{:10}".format("Uranus:"),format(f_uranus_weight_cjh,"10.2f"),s_unit_cjh)
print("{:10}".format("Neptune:"),format(f_neptune_weight_cjh,"10.2f"),s_unit_cjh)
print("{:10}".format("Pluto:"),format(f_pluto_weight_cjh,"10.2f"),s_unit_cjh)
