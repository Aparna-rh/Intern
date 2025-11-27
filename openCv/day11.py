# import cv2 as cv
# import numpy as np
# import matplotlib.pyplot as plt

# image = cv.imread("grp.png")
# cv.imshow("original", image)
# if image is None:
#     print("No images found ! please upload")
#     exit()

# gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)

# blur_gauss = cv.GaussianBlur(gray, (5,5), 0)
# adaptive_gauus= cv.adaptiveThreshold(gray, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY, 11, 2)

# kernel = np.ones((5,5), np.uint8())

# erosion = cv.erode(adaptive_gauus, kernel , iterations=1)
# dilation = cv.dilate(adaptive_gauus,kernel , iterations =1)
# opening  = cv.morphologyEx(adaptive_gauus, cv.MORPH_OPEN,  kernel)
# closing  = cv.morphologyEx(adaptive_gauus, cv.MORPH_CLOSE, kernel)

# # 4. Show all
# titles = ['Original Binary', 'Erosion (shrink)', 'Dilation (grow)', 
#           'Opening (clean noise)', 'Closing (fill holes)']
# images = [adaptive_gauus, erosion, dilation, opening, closing]

# plt.figure(figsize=(15,10))
# for i in range(5):
#     plt.subplot(2,3,i+1)
#     plt.imshow(images[1], cmap = 'gray')
#     plt.title(titles[i], fontsize=14)
#     plt.suptitle("Morphological images")
#     plt.axis("off")
# plt.tight_layout()
# plt.show()

import cv2
import numpy as np
import matplotlib.pyplot as plt


img = cv2.imread("shape.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5,5), 0)
thresh = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2)


contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)


img_contours = img.copy()
cv2.drawContours(img_contours, contours, -1, (0, 255, 0), 2)  # Green contours
print(len(contours))
# Shape detection
for cnt in contours:
    area = cv2.contourArea(cnt)
    if area < 200:  # Ignore tiny noise
        continue
    peri = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.02 * peri, True)
    print(len(approx))
    x, y, w, h = cv2.boundingRect(approx)

    circularity = 4 *np.pi *area / (peri *peri)
    aspect_ratio = w / float(h)
    
    if len(approx) == 4:  # Quadrilateral
        if 0.9 < aspect_ratio < 1.1:
            cv2.putText(img_contours, "Square", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        else:
            cv2.putText(img_contours, "Rectangle", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    elif circularity > 0.75 and 0.9 < aspect_ratio < 1.1:
        cv2.putText(img_contours, "Circle", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
    elif len(approx) == 3:
        cv2.putText(img_contours, "Triangle", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)  
    elif len(approx)==5:
        cv2.putText(img_contours, "Pentagon", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)  #font scale, color , thickness  

# Show results
plt.figure(figsize=(15, 8))
plt.subplot(1, 3, 1)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Original")
plt.axis('off')

plt.subplot(1, 3, 2)
plt.imshow(thresh, cmap='gray')
plt.title("Binary")
plt.axis('off')

plt.subplot(1, 3, 3)
plt.imshow(cv2.cvtColor(img_contours, cv2.COLOR_BGR2RGB))
plt.title(f"Found {len(contours)} Shapes!")
plt.axis('off')
plt.tight_layout()
plt.show()