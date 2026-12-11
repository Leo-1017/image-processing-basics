import cv2
import matplotlib.pyplot as plt

gray = cv2.imread("xray.jpg", 0)  # 0 loads it as grayscale

plt.hist(gray.ravel(), 256, [0, 256])
plt.title("Histogram")
plt.show()

bright = cv2.convertScaleAbs(gray, alpha=1.0, beta=50)    # brighter
contrast = cv2.convertScaleAbs(gray, alpha=1.5, beta=0)   # more contrast
equalized = cv2.equalizeHist(gray)                        # spreads out pixel values

cv2.imwrite("bright.jpg", bright)
cv2.imwrite("contrast.jpg", contrast)
cv2.imwrite("equalized.jpg", equalized)