# Color Temperature Classifier
# * Ask the user for the average blue and red channel intensity (0–255).
# * If blue is much higher than red, classify it as "Cool Temperature".
# * If red is much higher than blue, classify it as "Warm Temperature".
# * If both are close, print "Neutral".
# * Use a ternary operator to display "White Balance OK" if the difference is below 30, else "Adjust Needed".

blue = int(input("Enter the average blue channel intensity: "))
red = int (input("Enter the average red channel intensity: "))
Difference = blue - red
print(Difference)

if(blue > red):
    print("Cool Temperature")
elif(blue < red):
    print("Warm Temperature")
else:
    print("Neutral")

result = "White Balance Ok" if Difference < 30 else "Adjust Needed"
print(result)