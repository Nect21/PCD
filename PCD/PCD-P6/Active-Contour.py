#active contour
import numpy as np
import matplotlib.pyplot as plt 
from skimage import data, color
from skimage.filters import gaussian
from skimage.segmentation import active_contour

#Memuat citra contoh
image = data.astronaut()
image_gray = color.rgb2gray(image)

#Menggunakan Gaussian filter untuk menghaluskan citra
image_smooth = gaussian(image_gray, 3)

#Inisialisasi kurva Lingkaran awal di sekitar objek
s = np.linspace(0, 2*np.pi, 400)
r = 220 + 100*np.sin(s)
c = 320 + 100*np.cos(s)
init = np.array([r, c]).T

#Terapkan active contour untuk mendeteksi tepi
snake =  active_contour(image_smooth, init, alpha=0.015, beta=10, gamma=0.001)

#Plot hasilnya
fig, ax = plt.subplots(figsize=(7, 7))
ax.imshow(image_gray, cmap=plt.cm.gray)
ax.plot(init[:, 1], init[:, 0], '--r', lw=3, label='Inisialisasi Kurva')
ax.plot(snake[:, 1], snake[:, 0], '-b', lw=3, label='Active Contour')
ax.legend()
plt.show()
