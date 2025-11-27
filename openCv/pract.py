# import cv2 as cv
# import numpy as np
# import matplotlib.pyplot as plt
# img = cv.imread('puppie.png')        
# if img is None:
#     print("Image is not founf")
#     exit()


# gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
# blur = cv.GaussianBlur(gray, (5,5), 0)
# adaptive_gauss = cv.adaptiveThreshold(blur, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C,cv.THRESH_BINARY_INV, 11, 2) 

# # 3. Morphology starts here
# kernel = np.ones((5,5), np.uint8)   
# erosion  = cv.erode(adaptive_gauss, kernel, iterations=1)
# dilation = cv.dilate(adaptive_gauss, kernel, iterations=1)
# opening  = cv.morphologyEx(adaptive_gauss, cv.MORPH_OPEN,  kernel)
# closing  = cv.morphologyEx(adaptive_gauss, cv.MORPH_CLOSE, kernel)

# # 4. Show all
# titles = ['Original Binary', 'Erosion (shrink)', 'Dilation (grow)', 
#           'Opening (clean noise)', 'Closing (fill holes)']
# images = [adaptive_gauss, erosion, dilation, opening, closing]

# plt.figure(figsize=(15,10))
# for i in range(5):
#     plt.subplot(2, 3, i+1)
#     plt.imshow(images[i], cmap='gray')
#     plt.title(titles[i], fontsize=14)
#     plt.axis('off')

# plt.suptitle("Morphology Magic ", fontsize=20, fontweight='bold')
# plt.tight_layout()
# plt.show()

import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
img = cv.imread('image.png')        
if img is None:
    print("Image is not founf")
    exit()


gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
blur = cv.GaussianBlur(gray, (5,5), 0)
adaptive_gauss = cv.adaptiveThreshold(blur, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C,cv.THRESH_BINARY_INV, 11, 2) 

# 3. Morphology starts here
kernel = np.ones((5,5), np.uint8)   
erosion  = cv.erode(adaptive_gauss, kernel, iterations=1)
dilation = cv.dilate(adaptive_gauss, kernel, iterations=1)
opening  = cv.morphologyEx(adaptive_gauss, cv.MORPH_OPEN,  kernel)
closing  = cv.morphologyEx(adaptive_gauss, cv.MORPH_CLOSE, kernel)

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

plt.suptitle("Morphology Magic ", fontsize=20, fontweight='bold')
plt.tight_layout()
plt.show()