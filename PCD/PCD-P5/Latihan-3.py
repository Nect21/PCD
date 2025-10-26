# Operasi Transformasi - Pengurangan Noise Menggunakan Transformasi Fourier
import numpy as np
import cv2
import matplotlib.pyplot as plt

#Baca Gambar grayscale dengan noise
img = cv2.imread('gambar.jpg', 0)

# Terapkan Transformasi Fourier 2D
f = np.fft.fft2(img)
fshift = np.fft.fftshift(f)

# Menampilkan spektrum frekuensi
magnitude_spectrum = 20 * np.log(np.abs(fshift))

plt.subplot(131), plt.imshow(img, cmap='gray')
plt.title('Gambar Asli'), plt.axis('off')
plt.subplot(132), plt.imshow(magnitude_spectrum, cmap='gray')
plt.title('Spektrum Frekuensi'), plt.axis('off')

# Buat Filter Low-Pass
rows, cols = img.shape
crow, ccol = rows//2, cols//2
fshift[crow-30:crow+30, ccol-30:ccol+30] = 0

# Transformasi Fourier terbalik untuk mendapatkan kembali gambar
f_ishift = np.fft.ifftshift(fshift)
img_back = np.fft.ifft2(f_ishift)
img_back = np.abs(img_back)

# Tampilkan hasil filter Low-Pass
plt.subplot(133),plt.imshow(img_back, cmap='gray')
plt.title('Gambar Setelah Filter Low-Pass'), plt.axis('off')
plt.show()