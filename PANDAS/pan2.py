# series
import pandas as pd
# x=[3,4,5]
# var = pd.Series(x,index=['a','b','c'],dtype="float", name="python")
# print(var)
# print(type(var))
# print(var['b'])



# dic = {"name":['python','c','c++','java'],
#         "por":[12,13,14,15],
#         "rank":[1,4,3,2]}
# var1= pd.Series(dic)
# print(var1)



# s=pd.Series(12,index=[1,2,3,4,5,6])
# print(s)
# print(type(s))

s1=pd.Series(12,index=[1,2,3,4,5,6])
s2=pd.Series(12,index=[1,2,3,4])
print(s1+s2)