import numpy as np
import cv2

# Membaca gambar dalam format grayscale
image = cv2.imread('gambar.jpg', cv2.IMREAD_GRAYSCALE)

# Inisialisasi array histigram dengan panjang 256
histogram = np.zeros(256, dtype=int)

# Menghitung histogram secara manual
for i in range(image.shape[0]):
    for j in range(image.shape[1]):
        intensity = image[i, j]
        histogram[intensity] += 1
        
# Menampilkan hasil perhitungan histogram
print(histogram)