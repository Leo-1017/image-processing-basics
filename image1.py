import cv2
import numpy as np

img = cv2.imread("xray.jpg")
print("Shape:", img.shape)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
print("Min/Max pixel:", gray.min(), gray.max())
print("Pixel at (50, 50):", gray[50, 50])

blur = cv2.GaussianBlur(gray, (5, 5), 0)
cv2.imwrite("gray.jpg", gray)
cv2.imwrite("blur.jpg", blur)

cv2.imshow("Original vs Blur", np.hstack([gray, blur]))
cv2.waitKey(0)
cv2.destroyAllWindows()