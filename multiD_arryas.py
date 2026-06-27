import numpy as np


# Zero dimensional array 

array = np.array('A')
print(array.ndim)

#  It is a zero dimensional object 

array = np.array(['A', 'B', "C"])
print(array.ndim)

# It is a 1D object 


array = np.array([['A', 'B'],
                  ['D', 'E'],
                  ['F', 'G']])

print(array.ndim)

# It is a 2D object


array = np.array([[['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']], 
                  [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
                  [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],])

print(array.ndim)
print(array.shape)
# Since this array is a 3*3 matrix the follwoing outcome will show u a (3, 3, 3)
# which is just show u depth, rows, colums  
# It is a 3D  object

# Chain indexing 
print(array[0][1][1]) 

# Multidimensionl Chain indexing
print(array[0, 2, 2])

# Acees multi together

word = array[0, 1, 1] + array[1, 2, 2] + array[2, 0, 2]
print(word)
# E , I , C
