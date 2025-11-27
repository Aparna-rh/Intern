# #day9
import cv2 as cv
import os
import matplotlib.pyplot as plt

if not os.path.exists("toys.png"):
    print("Downloading test image...")
    url = "https://thumbs.dreamstime.com/b/group-cuddly-toys-18393587.jpg"
    import urllib.request
    urllib.request.urlretrieve(url, "toys.jpg")

img = cv.imread("toys.jpg")
print(img.shape)
print(img.size)
if img is None:
    raise FileNotFoundError("Image not loaded!")

# cv.imshow("original",img)
gray_scale = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# cv.imshow("Gray image", gray_scale)

#thresholding
ret, thresh_global = cv.threshold(gray_scale, 150, 230, cv.THRESH_BINARY) 
#global thresholding meaning all pixel value above 150 will be set to max value and below 150 will be set to 0
# cv.imshow("Threshold Global", thresh_global)

thresh_global_inv = cv.threshold(gray_scale, 127, 255, cv.THRESH_BINARY_INV)[1]
# #global inverse meaning all pixel value above 127 will be set to 0 and below 127 will be set to max value
# cv.imshow("Threshold Global Inverse", thresh_global_inv)

adaptive_gauss = cv.adaptiveThreshold(gray_scale, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY, 11, 2)
#adaptive mean meaning the threshold value is the mean of the neighborhood area
# cv.imshow("Adaptive Threshold Mean", adaptive_gauss)

# #blur 
blur_average = cv.blur(gray_scale,(5,5))
# cv.imshow("blur average", blur_average)

blur_guassian = cv.GaussianBlur(gray_scale,(5,5),0)
# cv.imshow("Gaussian blur", blur_guassian)

blur_median = cv.medianBlur(gray_scale,5)
# cv.imshow("median blur",blur_median)

blur_bilateral = cv.bilateralFilter(gray_scale, 9, 75, 75)
# cv.imshow("bilateral blur", blur_bilateral)

# Original & Grayscale
plt.figure(figsize=(18,14))

plt.subplot(4, 5, 1)
plt.imshow(gray_scale)
plt.title("1. Original Color")
plt.axis('off')

plt.subplot(4, 5, 2)
plt.imshow(gray_scale, cmap='gray')
plt.title("2. Grayscale")
plt.axis('off')


plt.subplot(4,5,3)
plt.imshow(thresh_global, cmap='gray')
plt.title("3.Global threshold")
plt.axis("off")

plt.subplot(4,5,4)
plt.imshow(thresh_global_inv, cmap='gray')
plt.title("4.Global threshold Inverse")
plt.axis("off")
 
plt.subplot(4,5,5)
plt.imshow(adaptive_gauss, cmap='gray')
plt.title("5.Adaptive gauss")
plt.axis("off")

plt.subplot(4,5,6)
plt.imshow(blur_average, cmap="gray")
plt.title("6.Average blur")
plt.axis("off")

plt.subplot(4,5,7)
plt.imshow(blur_guassian, cmap="gray")
plt.title("7.gaussian blur")
plt.axis("off")

plt.subplot(4,5,8)
plt.imshow(blur_bilateral, cmap="gray")
plt.title("8.bilateral blur")
plt.axis("off")
plt.show()

cv.waitKey(0)
cv.destroyAllWindows()

# import cv2 as cv
# import os
# if not os.path.exists("car.png"):
#     image= cv.imread("car.png")
#     print("Downloading image")
#     url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/data/sudoku.png"
#     import urllib.request
#     urllib.request.urlretrieve(url, "car.jpg")
#     img = cv.imread("car.jpg")
#     cv.imshow("original_img", img)  

   
# cv.waitKey(0)
# cv.destroyAllWindows()  