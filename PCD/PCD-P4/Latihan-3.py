import cv2
import numpy as np
import matplotlib.pyplot as plt

# Membaca gambar dalam format grayscale
image = cv2.imread('gambar.jpg', cv2.IMREAD_GRAYSCALE)

# Menghitung histogram 
histogram = cv2.calcHist([image], [0], None, [256], [0, 256])

# Menampilkan gambar dan histogram
plt.figure(figsize=(12, 6))

# Menampilkan gambar grayscale
plt.subplot(1, 2, 1)
plt.imshow(image, cmap='gray')
plt.title('Gambar Grayscale')
plt.axis('off')

# Menampilkan histogram
plt.subplot(1, 2, 2)
plt.plot(histogram, color='black')
plt.title('Histogram Gambar Grayscale')
plt.xlabel('Intensitas Piksel')
plt.ylabel('Frekuensi')

plt.tight_layout()
plt.show()