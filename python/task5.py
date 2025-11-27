# Object Detection Evaluator
# * Ask the user to input the confidence score (0–1) of the detected object and the bounding box area in pixels.
# * If confidence is high and area is large, print "Strong Detection".
# * If confidence is high but area is small, print "Possible Small Object".
# * If confidence is low, print "Weak Detection".
# * Then, using a ternary operator, print "Keep" if confidence is above 0.6 else "Ignore".

confidence = float(input("Enter the confidence score of Detected object: "))
Area  = int(input("Enter the bounding box area in pixels: "))

if(confidence > 0.9 and Area > 1000):
    print("Strong Detection")
elif(confidence >0.9 and Area < 500):
    print("possible small object")
elif(confidence < 0.3):
    print("Weak Detection")

Result = "keep" if confidence > 0.6 else "Ignore"
print (Result)

