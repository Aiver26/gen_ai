# import numpy as np
# import matplotlib.pyplot as plt
# import random as randint
# import pandas as pd
# from numpy.linalg import norm
# #one dimensional array
# oned_array=np.array([1,2,3,4])
# print(oned_array)

# twod_array=np.array([[1,2,3,4],[5,6,7,8]])
# print(twod_array)
# # # tell the dimension of the array
# print(twod_array.ndim)  
# # # size represent numeber of the item in the array
# print(twod_array.size)
# # # shape of the array
# print(twod_array.shape)
# # # indexing
# print(twod_array[0][2])
# print(twod_array[1][2])
# # # slicing
# print(twod_array[0:2,0:2])
# print(twod_array[0:4,1:4])
# # # vector
# row_vector=np.array([[1,2,3]])
# print(row_vector)
# column_vector=np.array([[4],[5],[6]])
# print(column_vector)
# print(row_vector.transpose())

# mat1=np.matrix("1,2,3,4;5,6,7,8")
# print(mat1)

# zeros_array=np.zeros((3,3),dtype=int)
# print(zeros_array)

# ones_array=np.ones((3,3),dtype=int)
# print(ones_array)
# print(ones_array*99)
# my_array=np.full((3,3),98)
# print(my_array)

# my_array=np.array([1,2,3,4])
# print(my_array)
# power_array=np.power(my_array,2)
# print(power_array)
# log_array=np.log(my_array)
# print(log_array)
# log2_array=np.log2(my_array)
# print(log2_array)
# log10_array=np.log10(my_array)
# print(log10_array)
# exp_array=np.exp(my_array)
# print(exp_array)

# xpoint=np.array([1,3])
# ypoint=np.array([2,4])
# plt.plot(xpoint,ypoint)
# plt.show()

# cgpa=np.array([6,6.5,7,7.8,8,8.6,9,9.2])
# package=np.array([4,4.5,5,5.5,6,6.7,7.5,8])
# font1={'family':'serif','color':'blue','size':15}
# font2={'family':'serif','color':'orange','size':20}
# plt.ylabel("CGPA")
# plt.xlabel("PACKAGE")
# plt.title("CGPA VS PACKAGE",fontdict=font2)
# plt.plot(cgpa,package,"*:g",ms=15,mec="orange",mfc="red",linewidth=2.4)
# plt.show()

# bar plot-it is work on numerical as well as categorial data 
# fruit = np.array (["apple","Banana","oraange","watermelon"])
# quantity=np.array([80,120,50,100])
# color=(["red","yellow","orange","green"])
# plt.bar(fruit,quantity,color=color)
# plt.show()


# fruit = np.array (["apple","Banana","oraange","watermelon"])
# quantity=np.array([80,120,50,100])
# color=(["red","yellow","orange","green"])
# plt.barh(fruit,quantity,color=color)
# plt.show()

# pieplot
# fruit=np.array(["apple","banana","orange","watermelon"])
# percentage_of_fruit=np.array([25,20,25,50])
# plt.pie(percentage_of_fruit,labels=fruit)
# plt.legend(title="fruit")
# plt.show()

# age_of_car=np.array([4,5,6,7,8])
# speed_of_car=np.array([150,140,130,120,110])
# plt.scatter(age_of_car,speed_of_car)
# plt.show()

# x=np.random.randint(40,100,(1,200))
# x=x.flatten()
# plt.hist(x,bins=20)
# plt.show()

# fruit_list=["apple","banana","orange","watermelon"]
# my_series=pd.Series(fruit_list,name="Fruit")
# print(my_series)

# list_of_list=[["apple",100],["banana",200],["orange",300],["watermelon",400]]
# df=pd.DataFrame(list_of_list,columns=["Fruit","Quantity"])
# print(df)

# df = pd.read_csv("")

# A = np.array([2,1,2,3,2,9])
# B = np.array([-2,-1,-2,-3,-2,-9])

# #  compute cosine similarity
# cosine = np.dot(A,B)/(norm(A)*norm(B))
# print("cosine similarity:",cosine)
