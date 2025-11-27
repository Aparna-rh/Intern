# # import cv2 as cv
# # import numpy as np
# # import matplotlib.pyplot as plt

# # img = np.zeros((600,800,3),np.uint8)+200
# # cv.rectangle(img,(0,500),(800,600),(0,100,0),-1)
# # cv.rectangle(img,(300,350),(600,500),(0,100,255),-1)
# # cv.line(img,(250,350),(450,200),(0,0,255),10)
# # cv.line(img,(450,200),(650,350),(0,0,255),10)

# # cv.rectangle(img,(400,420),(500,500),(300,200,0),-1)
# # cv.putText(img,"My house",(230,200),cv.FONT_HERSHEY_DUPLEX,2,(255,255,255),4)

# # def show(img):
# #     plt.figure(figsize=(13,8))
# #     plt.imshow(cv.cvtColor(img,cv.COLOR_BGR2RGB))
# #     plt.title("Blank image")
# #     plt.axis("off")
# #     plt.show()
# # show(img)

# import cv2 as cv
# import numpy as np
# import matplotlib.pyplot as plt

# # Blank canvas
# img = np.zeros((600,800,3),np.uint8) + 220

# # Road
# cv.rectangle(img, (0,500), (800,600), (50,50,50), -1)

# # Car body
# cv.rectangle(img, (200,380), (600,480), (0,0,255), -1)

# # Car roof
# cv.rectangle(img, (270,320), (530,380), (0,0,200), -1)

# # Windows
# cv.rectangle(img, (290,330), (380,375), (255,255,255), -1)
# cv.rectangle(img, (420,330), (510,375), (255,255,255), -1)

# # Wheels
# cv.circle(img, (280,480), 40, (0,0,0), -1)
# cv.circle(img, (520,480), 40, (0,0,0), -1)

# # Wheel centers
# cv.circle(img, (280,480), 20, (150,150,150), -1)
# cv.circle(img, (520,480), 20, (150,150,150), -1)

# # Text
# cv.putText(img, "My Car", (300,280), cv.FONT_HERSHEY_DUPLEX, 2, (0,0,0), 3)

# # Show image
# def show(img):
#     plt.figure(figsize=(13,8))
#     plt.imshow(cv.cvtColor(img, cv.COLOR_BGR2RGB))
#     plt.axis("off")
#     plt.title("Car Diagram")
#     plt.show()

# show(img)

# import cv2
# import matplotlib.pyplot as plt
# import numpy as np

# img = cv2.imread("image.png")
# # Convert to grayscale for single-channel histogram
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# # Method 1: Using OpenCV (fast)
# hist_cv = cv2.calcHist([gray], [0], None, [256], [0,256])

# # Method 2: Using NumPy + Matplotlib (more flexible)
# hist_np, bins = np.histogram(gray.ravel(), 256, [0,256])

# # Plot
# plt.figure(figsize=(12,4))

# plt.subplot(1,2,1)
# plt.title("Grayscale Image")
# plt.imshow(gray, cmap='gray')
# plt.axis('off')

# plt.subplot(1,2,2)
# plt.title("Histogram")
# # plt.plot(hist_cv, color='black')      # OpenCV version
# plt.bar(range(256), hist_np)
# plt.xlabel("Pixel intensity (0-255)")
# plt.ylabel("Number of pixels")
# plt.xlim([0,256])
# plt.show()



