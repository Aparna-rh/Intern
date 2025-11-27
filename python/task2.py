# Image Quality Decision
# * Ask the user to input the sharpness score (0–1) and noise level (0–1) of an image.
# * If sharpness is high but noise is also high, print "Needs noise reduction".
# * If sharpness is low, print "Blurry image".
# * If sharpness is good and noise is low, print "High-quality image".
# * Use a ternary operator to quickly print "Acceptable" if sharpness > noise else "Not acceptable".

Sharpness = int(input("Enter the score(0-1):"))
Noise = int(input("Enter the noise level (0-1):"))

if(Sharpness and Noise ==1):
    print("needs Noise Reduction")
elif(Sharpness ==0) :
    print("Blurry image")
else:
    print("High-quality image")

Result = "Acceptable" if Sharpness > Noise else "Not acceptable"
print(Result)