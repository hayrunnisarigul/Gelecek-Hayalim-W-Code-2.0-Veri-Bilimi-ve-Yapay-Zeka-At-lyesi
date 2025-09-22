import numpy as np

# Integer veri tipi ile bir boyutlu array
array = np.array([10, 20, 30, 40, 50], dtype=int)
print(f"Bir boyutlu array: {array}")
print(f"Veri tipi: {array.dtype}")
print(f"Boyut sayısı (ndim): {array.ndim}")
print(f"Şekil (shape): {array.shape}")
print(f"Eleman sayısı (size): {array.size}")

# İki boyutlu array
array_2d = np.array([[1, 2, 6, 7], [4, 3, 9, 5]])
print(f"İki boyutlu array:\n{array_2d}")
print(f"Boyut sayısı: {array_2d.ndim}")
print(f"Şekil (shape): {array_2d.shape}")
print(f"Eleman sayısı: {array_2d.size}")
print(f"Satır sayısı: {array_2d.shape[0]}")
print(f"Sütun sayısı: {array_2d.shape[1]}")

# Üç boyutlu array
array_3d = np.array([[[7, 5, 14], [21, 8, 11]], [[8, 6, 20], [14, 3, 9]]])
print(f"Üç boyutlu array:\n{array_3d}")
print(f"Boyut sayısı (ndim): {array_3d.ndim}")
print(f"Şekil (shape): {array_3d.shape}")
print(f"Eleman sayısı (size): {array_3d.size}")

# İki boyutlu arraydaki elemanlar
print("İki boyutlu array:")
print(array_2d)
print(f"2 elemanına ulaşma (0. satır, 1. sütun): {array_2d[0, 1]}")
print(f"7 elemanına ulaşma (0. satır, 3. sütun): {array_2d[0, 3]}")

print("\nÜç boyutlu array:")
print(array_3d)
print(f"9 elemanına ulaşma (1. katman, 1. satır, 2. sütun): {array_3d[1, 1, 2]}")
print(f"5 elemanına ulaşma (0. katman, 0. satır, 1. sütun): {array_3d[0, 0, 1]}")

print("İki boyutlu array:")
print(array_2d)

# 2,6 elemanlarına ulaşma (0. satır, 1:3 sütunlar)
slice_2_6 = array_2d[0, 1:3]
print(f"2,6 elemanları: {slice_2_6}")

# 3,9,5 elemanlarına ulaşma (1. satır, 1:4 sütunlar)
slice_3_9_5 = array_2d[1, 1:4]
print(f"3,9,5 elemanları: {slice_3_9_5}")

print("\nÜç boyutlu array:")
print(array_3d)

# 21,8,11 elemanlarına ulaşma (0. katman, 1. satır, tüm sütunlar)
slice_21_8_11 = array_3d[0, 1, :]
print(f"21,8,11 elemanları: {slice_21_8_11}")

# 6,20 elemanlarına ulaşma (1. katman, 0. satır, 1:3 sütunlar)
slice_6_20 = array_3d[1, 0, 1:3]
print(f"6,20 elemanları: {slice_6_20}")

# 5 satır 3 sütunluk sıfırlardan oluşan array
zeros_array = np.zeros((5, 3), dtype=int)
print("Sıfırlardan oluşan 5x3 array:")
print(zeros_array)

# 5 satır 3 sütunluk birlerden oluşan array
ones_array = np.ones((5, 3), dtype=int)
print("\nBirlerden oluşan 5x3 array:")
print(ones_array)

# Satır bazında birleştirme (vertical stacking)
vertical_concat = np.vstack((zeros_array, ones_array))
print("\nSatır bazında birleştirme (vstack):")
print(f"Sonuç array şekli: {vertical_concat.shape}")
print(vertical_concat)

# Sütun bazında birleştirme (horizontal stacking)
horizontal_concat = np.hstack((zeros_array, ones_array))
print("\nSütun bazında birleştirme (hstack):")
print(f"Sonuç array şekli: {horizontal_concat.shape}")
print(horizontal_concat)

# np.concatenate ile satır bazında birleştirme
concat_axis0 = np.concatenate((zeros_array, ones_array), axis=0)
print(f"\nnp.concatenate (axis=0) şekli: {concat_axis0.shape}")

# np.concatenate ile sütun bazında birleştirme  
concat_axis1 = np.concatenate((zeros_array, ones_array), axis=1)
print(f"np.concatenate (axis=1) şekli: {concat_axis1.shape}")