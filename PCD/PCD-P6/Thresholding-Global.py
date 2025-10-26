import cv2
import matplotlib.pyplot as plt

image = cv2.imread('gambar.jpg',0)
_, thresholded_image = cv2.threshold(image,128, 255, cv2.THRESH_BINARY)

plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.imshow(image,cmap='gray')
plt.title('Gambar Asli')

plt.subplot(1,2,2)
plt.imshow(thresholded_image, cmap='gray')
plt.title('Hasil Threshold Global')

plt.show()
