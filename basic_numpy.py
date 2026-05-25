#basic_numpy.py

# How to create arrap via numpy

import numpy as np

###  Method:- 1

a = [1,2,3]
arr = np.array(a)
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of a ---> no of rows and columns


#### method:- 2

arr = np.array([[1,2,3], [4,5,6]])
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of a ---> no of rows and columns


##########################################
# inbuilt methods to initialize arrays
##########################################

# 1.a np.arrange

arr = np.arange(10, )
print(arr)

# 1.b np.ranage (start, stop, step)

arr = np.arange(1, 10, 2)
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of a ---> no of rows and columns


# 1.c linspace
arr = np.linspace(1, 10, 5, dtype = int)
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of array ---> no of rows and columns

# 1.d logspace
arr = np.logspace(1, 5, 5, dtype = int)
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of array ---> no of rows and columns



# 2.a. Arry with Zeros (single Dimention array)

arr =  np.zeros(10)
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of array ---> no of rows and columns


# 2.b. Arry with Zeros (multi Dimention array)

arr =  np.zeros([3,3], bool)
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of array ---> no of rows and columns


# 3.a. Arry with ones (single Dimention array)

arr =  np.ones(5)
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of array ---> no of rows and columns


# 3.b. Arry with ones (multi Dimention array)

arr =  np.ones([3,3], int)
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of array ---> no of rows and columns



# 4.a. Arry with specific number (single Dimention array)

arr =  np.full(5, 2)
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of array ---> no of rows and columns


# 4.b. Arry with specific number (multi Dimention array)

arr =  np.full([3,3], 6, int)
print(arr)
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of array ---> no of rows and columns


# 5. Unintitalized array

arr = np.empty([2,3], int)    
print(arr)        # ---> uninitialized array
print(type(arr))
print(arr.ndim)   # -> dimention of Array
print(arr.shape)  # -> shape of array ---> no of rows and columns

