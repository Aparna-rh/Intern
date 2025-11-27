# # import cv2 as cv
# # import os
# # import matplotlib.pyplot as plt

# # image = cv.imread("grp.png")
# # # cv.imshow("original image",image)

# # gray_scale = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
# # # cv.imshow("gray scale image", gray_scale)

# # hsv_image = cv.cvtColor(image, cv.COLOR_BGR2HSV)
# # # cv.imshow("HSV image", hsv_image)

# # ret, global_threshold = cv.threshold(gray_scale, 130,200, cv.THRESH_BINARY)
# # # cv.imshow("global threshold", global_threshold)

# # threshold_global_inverse = cv.threshold(gray_scale, 136, 234, cv.THRESH_BINARY_INV)[1]
# # # cv.imshow("global inverse", threshold_global_inverse)

# # adaptive_gaussian = cv.adaptiveThreshold(gray_scale, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY, 11,12)
# # # cv.imshow("adaptive gaussian", adaptive_gaussian)

# # average_blur = cv.blur(gray_scale,(5,5))
# # gaussian_blur = cv.GaussianBlur(gray_scale,(5,5),0)
# # median_blur = cv.medianBlur(gray_scale,5)
# # bileteral_blur = cv.bilateralFilter(gray_scale, 9,76,76)

# # sobelx = cv.Sobel(gray_scale, cv.CV_64F, 1,0, ksize = 5)
# # sobely =cv.Sobel(gray_scale, cv.CV_64F, 0,1, ksize =5)
# # cv.imshow("sobelx", sobelx)
# # cv.imshow("sobely", sobely)


# # plt.figure(figsize=(14,18))

# # plt.subplot(3,4,1)
# # plt.imshow(image)
# # plt.title("original image")
# # plt.axis("off")

# # plt.subplot(3,4,2)
# # plt.imshow(gray_scale)
# # plt.title("gray scale")
# # plt.axis("off")

# # plt.subplot(3,4,3)
# # plt.imshow(global_threshold)
# # plt.title("Global threshold")
# # plt.axis("off")

# # plt.subplot(3,4,4)
# # plt.imshow(threshold_global_inverse)
# # plt.title("Global Inverse")
# # plt.axis("off")

# # plt.subplot(3,4,5)
# # plt.imshow(adaptive_gaussian)
# # plt.title("adaptive gaussian")
# # plt.axis("off")


# # plt.subplot(3,4,6)
# # plt.imshow(average_blur)
# # plt.title("average blur")
# # plt.axis("off")

# # plt.subplot(3,4,7)
# # plt.imshow(median_blur)
# # plt.title("Median blur")
# # plt.axis("off")

# # plt.subplot(3,4,8)
# # plt.imshow(gaussian_blur)
# # plt.title("gaussian blur")
# # plt.axis("off")

# # plt.subplot(3,4,9)
# # plt.imshow(bileteral_blur)
# # plt.title("bilateral blur")
# # plt.axis("off")

# # plt.show()

# # cv.waitKey()
# # cv.destroyAllWindows()

# import cv2 as cv
# import matplotlib.pyplot as plt
# import os 
# import numpy as np

# image = cv.imread("image.png")

# cv.imshow("original image",image)
# gray_scale = cv.cvtColor(image , cv.COLOR_BGR2GRAY)
# # cv.imshow("Gray scale", gray_scale)
# ret , global_threshold = cv.threshold(gray_scale, 127,200, cv.THRESH_BINARY)
# threshold_global_inverse = cv.threshold(gray_scale, 127,200,cv.THRESH_BINARY_INV)[1]
# adaptive_gaussian = cv.adaptiveThreshold(gray_scale, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY, 11,12)

# average_blur = cv.blur(gray_scale,(5,5))
# gaussian_blur = cv.GaussianBlur(gray_scale,(5,5),0)
# median_blur = cv.medianBlur(gray_scale,5)
# bileteral_blur = cv.bilateralFilter(gray_scale, 9,76,76)

# Sobelx = cv.Sobel(gray_scale, cv.CV_64F, 1, 0, ksize=1)
# Sobely = cv.Sobel(gray_scale, cv.CV_64F, 0, 1, ksize=5)
# sobel_combined = cv.magnitude(Sobelx, Sobely)        # Combine X and Y
# sobel_combined = np.uint8(sobel_combined / sobel_combined.max() * 255)

# # Canny – the king of edge detection
# edges_canny = cv.Canny(gray_scale, 50, 150)

# # Bonus: Canny on denoised image (best practice!)
# edges_canny_best = cv.Canny(gaussian_blur, 50, 150)


# plt.figure(figsize=(16,20))

# plt.subplot(4,4,1)
# plt.imshow(image)
# plt.title("original image")
# plt.axis("off")

# plt.subplot(4,4,2)
# plt.imshow(gray_scale)
# plt.title("gray scale")
# plt.axis("off")

# plt.subplot(4,4,3)
# plt.imshow(global_threshold)
# plt.title("Global threshold")
# plt.axis("off")

# plt.subplot(4,4,4)
# plt.imshow(threshold_global_inverse)
# plt.title("Global Inverse")
# plt.axis("off")

# plt.subplot(4,4,5)
# plt.imshow(adaptive_gaussian)
# plt.title("adaptive gaussian")
# plt.axis("off")


# plt.subplot(4,4,6)
# plt.imshow(average_blur)
# plt.title("average blur")
# plt.axis("off")

# plt.subplot(4,4,7)
# plt.imshow(median_blur)
# plt.title("Median blur")
# plt.axis("off")

# plt.subplot(4,4,8)
# plt.imshow(gaussian_blur)
# plt.title("gaussian blur")
# plt.axis("off")

# plt.subplot(4,4,9)
# plt.imshow(bileteral_blur)
# plt.title("bilateral blur")
# plt.axis("off")

# plt.subplot(4,4,10)
# plt.imshow(Sobelx)
# plt.title("Sobel X")
# plt.axis("off")

# plt.subplot(4,4,11)
# plt.imshow(Sobely)
# plt.title("Sobel y")
# plt.axis("off")

# plt.subplot(4,4,12)
# plt.imshow(edges_canny)
# plt.title("Canny edge")
# plt.axis("off")

# plt.subplot(4,4,13)
# plt.imshow(edges_canny_best)
# plt.title("best edge canny")
# plt.axis("off")

# plt.show()
# cv.waitKey(0)

import cv2
import numpy as np
import matplotlib.pyplot as plt


img = cv2.imread('image.png')        
if img is None:
    print("Image nahi mili! sudoku.jpg daal folder mein")
    exit()


gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5,5), 0)
adaptive_gauss = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                       cv2.THRESH_BINARY_INV, 11, 2) 

# 3. Morphology starts here
kernel = np.ones((5,5), np.uint8)   

erosion  = cv2.erode(adaptive_gauss, kernel, iterations=1)
dilation = cv2.dilate(adaptive_gauss, kernel, iterations=1)
opening  = cv2.morphologyEx(adaptive_gauss, cv2.MORPH_OPEN,  kernel)
closing  = cv2.morphologyEx(adaptive_gauss, cv2.MORPH_CLOSE, kernel)

# 4. Show all
titles = ['Original Binary', 'Erosion (shrink)', 'Dilation (grow)', 
          'Opening (clean noise)', 'Closing (fill holes)']
images = [adaptive_gauss, erosion, dilation, opening, closing]

plt.figure(figsize=(15,10))
for i in range(5):
    plt.subplot(2, 3, i+1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i], fontsize=14)
    plt.axis('off')

plt.suptitle("Morphology Magic – Watch the holes and noise disappear!", 
             fontsize=20, fontweight='bold')
plt.tight_layout()
plt.show()