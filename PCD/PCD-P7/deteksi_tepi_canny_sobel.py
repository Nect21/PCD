import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("gambar.jpg", 0)

blurred_img = cv2.GaussianBlur(img, (5,5), 0)

sobelx = cv2.Sobel(blurred_img, cv2.CV_64F, 1, 0, ksize=3)
sobely = cv2.Sobel(blurred_img, cv2.CV_64F, 0, 1, ksize=3)
sobel = np.hypot(sobelx, sobely)

canny_edges =cv2.Canny(blurred_img, 100, 200) 

plt.figure(figsize=(10,5))
plt.subplot(1, 3, 1)
plt.title("Citra Asli")
plt.imshow(img, cmap='gray')

plt.subplot(1, 3, 2)
plt.title("Deteksi Tepi Sobel")
plt.imshow(sobel, cmap='gray')

plt.subplot(1, 3, 3)
plt.title("Deteksi Tepi Canny")
plt.imshow(canny_edges, cmap='gray')

plt.show()