import cv2
import numpy as np
import matplotlib.pyplot as plt

# Membaca gambar dalam format grayscale
image = cv2.imread('gambar.jpg', cv2.IMREAD_GRAYSCALE)

# Menggunakan Histogram Equalization pada gambar grayscale
equalized_image = cv2.equalizeHist(image)

# Menampilkan gambar asli dan hasil equalization
plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.imshow(image, cmap='gray')
plt.title('Gambar Asli') 
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(equalized_image, cmap='gray')
plt.title('Gambar Setelah Histogram Equalization')
plt.axis('off')

plt.tight_layout()
plt.show()