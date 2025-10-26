import cv2
import matplotlib.pyplot as plt

image = cv2.imread('gambar.jpg',0)
adaptive_thresh =cv2.adaptiveThreshold(image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)

plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.imshow(image,cmap='gray')
plt.title('Gambar Asli')

plt.subplot(1,2,2)
plt.imshow(adaptive_thresh, cmap='gray')
plt.title('Adaptive Treshold')

plt.show()
