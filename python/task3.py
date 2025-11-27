# .Frame Difference Motion Detector
# * Ask the user for two pixel intensity values representing two consecutive frames.
# * Calculate their difference.
# * If the difference is greater than 40, print "Motion Detected", otherwise "No Motion".
# * Use a ternary operator to print "Alert" if motion is detected, else "Stable Frame".

pixel_1 = int(input("Enter the intensity for first pixel: "))
pixel_2  =int(input("Enter the intensity for second pixel:"))
Difference = pixel_1 - pixel_2
print(Difference)
if(Difference > 40):
    result="Motion Detection"
else:
    result="No Motion"

Result = "Alert" if result=="Motion Detection" else "Stable Frame"
print(Result)