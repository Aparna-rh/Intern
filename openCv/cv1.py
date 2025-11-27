# #day5

# import cv2
# img = cv2.imread("puppy.png")
# # if img is None:
# #     print("image not found or unable to load")
# # else:
# #     cv2.imshow("puppy", img)
# #     cv2.waitKey(0)  #wait unlimited times 
# #     cv2.destroyAllWindows()


# #print the shape ofthe image
# print(img.shape)

# print(img.size)

# #datatype
# print(img.dtype)
# print(img,'dffgfg')
# print(img[1799,3199]) #row =1799 ,col = 3199

#day6

#save the image
# import cv2 as cv
# cv.imwrite("puppie.png",img  ) #label and img name

# #Excercise 
# #Create a empty list to store images
# # load 5 images and print the details
#    #shape, size, dtype,pixel at (100,100)
# # display each image for 2 sec
# # save all in jpg version
# import os
# import cv2 as cv
# image_file = ["flower.png","gadgets.png","parrot.png","image.png", "puppy.png"]
# images =[]
# for file in image_file:
#     img = cv.imread(file)
#     if img is not None:
#         images.append(img)
#         print(f" Details of {file}")
#         print("shape:", img.shape)
#         print("size:", img.size)
#         print("dtype:",img.dtype)
#         print("pixel:",img[100,100])
#         cv.imshow("images",img)
#         cv.waitKey(2000)
#         cv.destroyAllWindows()
#     else:
#         print(f"Failed to load {file}")
# # os.mkdir("jpg_images")
# for i ,j  in enumerate(images): #i - index, j - variable for loop 
#     cv.imwrite(f"images/image{i+1}.jpg",j) #change png to jpg 

# # pixel inspector
# import cv2 as cv
# image = cv.imread("flower.png")
# if image is None:
#     print("Image not found")
# else:
#     print("Image is found")
#     print(image.shape)
#     row = int(input("Enter the pixel value of row:"))
#     column = int(input("Enter the pixel value ofcolumn:"))
#     if(0 < row < image.shape[0] and 0 < column < image.shape[1]):
#         print("Shape:", image.shape)
#         print("Size:", image.size)
#         print("dtype:", image.dtype)
#         print("pixel of row and column",image[row,column])
#     else:
        # print("pixel value is not available")

# #center pixel finder
# import cv2 as cv
# image = cv.imread("gadgets.png")
# if image is not None:
#     h,w= image.shape[:2]
#     cx,cy = h//2 , w//2
#     print(f"central pixel {cx,cy}", image[cx,cy])
#     cv.imshow("Center pixel", image)
#     cv.waitKey(0)
#     cv.destroyAllWindows()

# #webcam (using vdos)

# # print(ord('q'))

# import cv2 as cv
# cap = cv.VideoCapture(0) #0 - web camera
# if not cap.isOpened():
#     print("camera is not found")
#     exit()

# while True:
#     ret , frame = cap.read()
#     if not ret:
#         break
#     cv.imshow("Live webcam", frame)
#     if cv.waitKey(1) & 0xFF == ord('q'):
#         break
# cap.release()
# cv.destroyAllWindows()


# # #tosave

# import cv2 as cv
# cap = cv.VideoCapture(0)
# count =0
# while True:
#     ret , frame = cap.read()
    
#     cv.imshow("Live webcam", frame)
#     if cv.waitKey(1) & 0xFF == ord('s'):
#         cv.imwrite(f"saved_frame_{count}.jpg", frame)
#         count +=1
#         print("Frame saved")
#     if cv.waitKey(1) & 0xFF == ord('q'):
#         break
# cap.release()
# cv.destroyAllWindows()

#day7

#resizing the image
# cv2.resize(src, dsize, interpolation)

#src : the image to be reisized
#dsize : the desired size ofthe image
#interpolation : the interpolation method used to resize the image
#method to use
#cv2.INTER_LINEAR   good for enlarging
#cv2.INTER_AREA     basic for shrinking
#cv2.INTER.CUBIC  better but slower for enlarging

# import cv2 as cv
# img =cv.imread("puppy.png")
# print(img.shape)
# resized_img = cv.resize(img ,(1000, 2500), interpolation =cv.INTER_AREA )
# cv.imwrite("resized_img.jpg", resized_img)

# cv.imshow("original_img",img )
# cv.imshow("resized_img", resized_img)

# cv.waitKey(0)
# cv.destroyAllWindows()


# import cv2 as cv
# img =cv.imread("puppy.png")
# print(img.shape)
# resized_img = cv.resize(img ,(3500, 2000), interpolation =cv.INTER_CUBIC )
# cv.imwrite("resized_img.jpg", resized_img)

# cv.imshow("original_img",img )
# cv.imshow("resized_img", resized_img)

# cv.waitKey(0)
# cv.destroyAllWindows()

#cropping the image

# import cv2 as cv
# image = cv.imread("parrot.png")
# print(image.shape)
# crop_image= image[100:300, 100:300]   #img[y:y+h , x:x+w]
# cv.imshow("crop_image", crop_image)
# cv.imshow("original_img ", image)

# cv.waitKey(0)
# cv.destroyAllWindows()

#flipping the image
import cv2 as cv
import matplotlib.pyplot as plt
img = cv.imread("gadgets.png")
flip_horizontal = cv.flip(img, 1)
flip_vertical = cv.flip(img, 0)
flip_both = cv.flip(img, -1)
original_img  = cv.imshow("original",img)
# cv.imshow("horizontal", flip_horizontal)
# cv.imshow("vertical",flip_vertical)
# cv.imshow("both", flip_both)
plt.figure(figsize=(14,18))
plt.subplot(2,2,1);plt.imshow(img);plt.title("original image");plt.axis("off")
plt.subplot(2,2,2);plt.imshow(flip_horizontal);plt.title("horizontal image ");plt.axis("off")
plt.subplot(2,2,3);plt.imshow(flip_vertical);plt.title("vertical image ");plt.axis("off")
plt.subplot(2,2,4);plt.imshow(flip_both);plt.title("Hori and verti");plt.axis("off")
plt.show()
cv.waitKey(0)
cv.destroyAllWindows()

#rotate image
# import cv2 as cv
# img = cv.imread("parrot.png")
# rotate_90_clockwise =cv.rotate(img, cv.ROTATE_90_CLOCKWISE)
# rotate_90_counter_clockwise =cv.rotate(img, cv.ROTATE_90_COUNTERCLOCKWISE)
# rotate_180 = cv.rotate(img , cv.ROTATE_180)

# cv.imshow("original", img)
# cv.imshow("rotate_90_cw", rotate_90_clockwise)
# cv.imshow("rotate_90_ccw", rotate_90_counter_clockwise)
# cv.imshow("rotate_180", rotate_180)

# cv.waitKey(0)
# cv.destroyAllWindows()

# import cv2 as cv
# src = cv.imread('gadgets.png')  # Read the image

# # Convert to Grayscale
# gray_image = cv.cvtColor(src, cv.COLOR_BGR2GRAY)

# # Display
# cv.imshow("Original Image", src)
# cv.imshow("Grayscale Image", gray_image)
# cv.waitKey(0)
# cv.destroyAllWindows()

# #color conversion
# import cv2 as cv
# src = cv.imread("gadgets.png")  
# # Convert to Grayscale
# gray_image = cv.cvtColor(src, cv.COLOR_BGR2GRAY)
# cv.imshow("Grayscale Image", gray_image)
# cv.waitKey(0)
# cv.destroyAllWindows()

# # Convert to HSV - Object tracking
# hsv_image = cv.cvtColor(src, cv.COLOR_BGR2HSV)  
# cv.imshow("HSV Image", hsv_image)
# cv.waitKey(0)                           
# cv.destroyAllWindows()

# # Convert to LAB - Color enhancement, skin tone detection
# lab_image = cv.cvtColor(src, cv.COLOR_BGR2Lab)  
# cv.imshow("LAB Image", lab_image)               
# cv.waitKey(0)
# cv.destroyAllWindows()  

# # Convert to RGB
# rgb_image = cv.cvtColor(src, cv.COLOR_BGR2RGB)
# cv.imshow("RGB Image", rgb_image)
# cv.waitKey(0)
# cv.destroyAllWindows()

# #convert to YCrCb - used in compression & skin detection
# YCrCb_image = cv.cvtColor(src, cv.COLOR_BGR2YCrCb)
# cv.imshow("YCrCb image", YCrCb_image)
# cv.waitKey(0)
# cv.destroyAllWindows()

# import cv2 as cv
# img = cv.imread("parrot.png")
# gray_img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)  
# cv.imshow("gray_img", gray_img)
# hsv_img = cv.cvtColor(img, cv.COLOR_BGR2HSV)
# cv.imshow("hsv_img", hsv_img)
# lab_img = cv.cvtColor(img, cv.COLOR_BGR2Lab)
# cv.imshow("lab_img", lab_img)
# ycrcb_img = cv.cvtColor(img, cv.COLOR_BGR2YCrCb)
# cv.imshow("ycrcb_img", ycrcb_img)
# cv.waitKey(0)
# cv.destroyAllWindows()


