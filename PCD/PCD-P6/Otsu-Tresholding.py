import cv2
import matplotlib.pyplot as plt

image = cv2.imread('gambar.jpg',0)
_, otsu_thresh = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.imshow(image,cmap='gray')
plt.title('Gambar Asli')

plt.subplot(1,2,2)
plt.imshow(otsu_thresh, cmap='gray')
plt.title('Otsu Tresholding')

plt.show()
