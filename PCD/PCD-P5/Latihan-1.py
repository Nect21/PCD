#Operasi Point - Pengubahan kontras Menggunakan Penskalaan kontras (Contrast Stretching)
import cv2
import numpy as np
import matplotlib.pyplot as plt

#Baca Gambar grayscale dengan rentang intensitas 50-200
img = cv2.imread('gambar.jpg', 0)

#Operasi Penskalaan Kontras
min_val = np.min(img)
max_val = np.max(img)
stretched_img = 255 * (img - min_val) / (max_val - min_val)

#Konversi kembali ke tipe uint8
stretched_img = np.uint8(stretched_img)

#Tampilkan gambar asli dan hasil penskalaan kontras
plt.subplot(121), plt.imshow(img, cmap='gray')
plt.title('Gambar Asli dengan Kontras Rendah'), plt.axis('off')
plt.subplot(122), plt.imshow(stretched_img, cmap='gray')
plt.title('Gambar Setelah Penskalaan Kontras'), plt.axis('off')
plt.show()