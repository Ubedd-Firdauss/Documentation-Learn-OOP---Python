import numpy as np
from numpy.linalg import norm

print("===========VECTOR & UNIT VECTOR===========")
a = np.array([3, 4])
print("Vector a: \n", a)
length = np.linalg.norm(a) # Phytagorean theorem to calculate the length of vector a

unit = a / length #Menskalakan vektor a dengan panjangnya untuk mendapatkan unit lebih kecil
print('Percentage of unit vector a \n:', unit)

print("===========Dot product & similarity=========== ")
c = np.array([2, 4])
d = np.array([1, 3])
dot_product = np.dot(c, d)  # Dot product of vectors c and d
print("Dot product of c and d: ", dot_product)
cos_similarty = np.dot(c,d) / (norm(c) * norm(d))  # Cosine similarity formula
print("Cosine similarity between c and d: ", cos_similarty)

print("===========CROSS PRODUCT===========")
e = np.array([1, 2, 3])
f = np.array([4, 5, 6])
cross_product = np.cross(e, f)  # Cross product of vectors e and f
print("Cross product of e and f: ", cross_product)