#Operasi Spasial - Deteksi Tepi Menggunakan Filter Sobel
import cv2
import numpy as np
import matplotlib.pyplot as plt

#Baca gambar grayscale
img = cv2.imread('gambar.jpg', 0)

#Terapkan Operator Sobel untuk mendeteksi tepi
sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=5) #Tepi Vertikal 
sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=5) #Tepi Horizontal

# Gabungkan gradien Sobel X dan Y
sobel_combined = cv2.magnitude(sobelx, sobely)

# Tampilkan gambar asli dan hasil deteksi tepi Sobel
plt.subplot(131), plt.imshow(img, cmap='gray')
plt.title('Gambar Asli'), plt.axis('off')
plt.subplot(132), plt.imshow(np.abs(sobelx), cmap='gray')
plt.title('Tepi Vertikal Sobel'), plt.axis('off')
plt.subplot(133), plt.imshow(sobel_combined, cmap='gray')
plt.title('Tepi Gabungan Sobel'), plt.axis('off')
plt.show()