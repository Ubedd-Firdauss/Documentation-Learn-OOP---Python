import numpy as np
print(np.__version__ )

print("===========ARRAY CREATION 1===========")
# array 1D
array1D = np.array([1,2,3,4,5])
print("Array 1D: \n", array1D)
# array 2D
array2D = np.array([[1,2,3],[4,5,6]])
print("Array 2D:\n", array2D)
#array 3D
array3D = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print("Array 3D:\n", array3D)

print("===========ARRAY CREATION 2===========")

# array with specific data type
np.zeros((2,3)) # creates a 2D array filled with zeros
np.ones((3,4)) 
np.empty((4,3))
np.eye(3) # creates a 2D identity matrix
np.arange(0, 10, 2) # creates an array with values from 0 to 10 with a step of 2
np.linspace(0, 1, 5)  # 5 nilai dari 0 sampai 1 → [0. , 0.25, 0.5, 0.75, 1.]
print("Array of zeroes: \n", np.zeros((2,3)))
print("Array of ones: \n", np.ones((3,4)))
print("Array of empty: \n", np.empty((4,3)))
print("Identity matrix: \n", np.eye(3))
print("Array with range: \n", np.arange(0, 10, 2))
print("Array with linspace: \n", np.linspace(0, 1, 5))

print("===========DATA TYPE===========")

arr = np.array([[1, 2, 3], [4, 5, 6]]) #original array
print("Original Array:\n", arr)
# Change data type of the array
arr.dtype = 'float64'  # Change data type to float64
print("Array after changing data type:\n", arr)

print("===========ARRAY MANIPULATION===========")

a = np.array([10, 20, 30, 40, 50])
print("Original array:", a)
a[1] = 100  # Change the first element
print("Array after changing first element:", a)
a[1:3] = [200, 300]  # Change a slice of the array // batas terakhirnya sebelum 3 
print("Array after changing elements:\n", a)

print("===========RESHAPING AND TRANSPOSE===========")

a = np.arange(10)
print("original array", a)
a = a.reshape(2, 5)  # Reshape to 2 rows and 5 columns
print("Reshaped array:\n", a)
b = np.array([[1, 2, 3], [4, 5, 6]])
print("Array b:\n", b)
c =  np.transpose(b)  # Transpose the array
print("Transposed array:\n", c)

print("===========ARRAY OPERATIONS===========")

a = np.array([1, 2, 3], dtype='int16')
b = np.array([4.1, 5.1, 6.1], dtype='float32')
print("Array a:", a)
print("Array b:", b)

#LATIHAN
print("===========EXERCISE===========")
array1D = np.array([0,1,2,3,4,5,6,7,8,9]) 
print("Array 1D:", array1D)
array1D = array1D.reshape(2, 5)  # Reshape to 2 rows and 5 columns
print("Reshaped Array 1D:\n", array1D)
array1D[0:2, 1:3]
print("Slice of Array 1D: \n", array1D[0:2, 1:3])  # Slice the array baris ke 2 dan elemen ke 3
print("Slice of Array 1D: \n", array1D[:4, 3:])
np.ones((3, 3))  # Create an array of ones with integer type
print("Ones Array:\n", np.ones((3, 3)))  # Create an empty array with shape (3, 3)