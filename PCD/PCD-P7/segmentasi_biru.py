import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("images.jpg")

hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

lower_blue = np.array([100, 150, 50])
upper_blue = np.array([130, 255, 255])

mask = cv2.inRange(hsv_img, lower_blue, upper_blue)

segmentend_img = cv2.bitwise_and(img, img ,mask=mask)

plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.title("Citra Asli")
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

plt.subplot(1, 2, 2)
plt.title("Gambar segmentasi biru")
plt.imshow(cv2.cvtColor(segmentend_img, cv2.COLOR_BGR2RGB))

plt.show()