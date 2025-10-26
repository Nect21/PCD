import cv2
import numpy as np
import matplotlib.pyplot as plt
# Membaca gambar dalam format grayscale
gambar = cv2.imread('gambar.jpg', cv2.IMREAD_GRAYSCALE)
def histogram_specification(source, target):
    # hitung histogram dan distribusi kumulatif gambar sumber
    hist_source, _ = np.histogram(source.flatten(), 256, [0, 256])
    cdf_source = hist_source.cumsum()
    cdf_source = (256 * cdf_source / cdf_source[-1]).astype(np.uint8)

    # hitung histogram dan distribusi kumulatif gambar target
    hist_target, _ = np.histogram(target.flatten(), 256, [0, 256])
    cdf_target = hist_target.cumsum()
    cdf_target = (256 * cdf_target / cdf_target[-1]).astype(np.uint8)

    # Ciptakan peta intensitas
    mapping = np.zeros(256, dtype=np.uint8)
    for i in range(256):
        diff = np.abs(cdf_target - cdf_source[i])
        mapping[i] = np.argmin(diff)

    # Terapkan peta intensitas pada gambar sumber
    return mapping[source]

gambar_target = cv2.imread('gambar.jpg', 0)

gambar_spesifikasi = histogram_specification(gambar, gambar_target)

plt.subplot(1,2,1)
plt.title('gambar Asli')
plt.imshow(gambar, cmap='gray')

plt.subplot(1,2,2)
plt.title('Gambar Spesifikasi')
plt.imshow(gambar_spesifikasi, cmap='gray')
plt.show()