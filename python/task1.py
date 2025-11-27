# Brightness Stability Checker
# * Ask the user to enter the average brightness of three consecutive frames in a video (each between 0–255).
# * Find the average brightness and print whether the lighting is Stable, Flickering, or Too Dark based on your logic.
# * Then use a ternary operator to display "Good lighting" if the average brightness is above 120, else "Poor lighting".

First = int(input("Enter the average brightness of the first frame:"))
Second = int(input("Enter the average brightness of the second frame:"))
Third = int(input("Enter the average brightness of the third frame:"))
average = (First + Second +Third)/3
print(average)

if(average >50):
    print("It is too dark")
elif(average <50):
    print("It is Flickering")
else:
    print("Stable")

average_brightness=255
Result = "Good lighting" if average_brightness >120 else "poor lighting"
print(Result)


