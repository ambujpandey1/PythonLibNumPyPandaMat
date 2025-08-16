#  2d array- DataFram
import pandas as pd
# l=[1,2,3,4,5,6]
# var = pd.DataFrame(l)
# print(var)
# print(type(var))


# d={'a':[1,2,3,4,5],"s":[1,2,3,4,5]}  # length are same
# var = pd.DataFrame(d)
# print(var)

# var = pd.DataFrame(d,columns=['a'])
# print(var)


# var = pd.DataFrame(d,columns=['a'],index=["a","b","c","d","e"])
# print(var)


# d={'a':[1,2,3,4,5],"s":[6,7,8,9,10],'p':[11,12,13,14,15],"q":[16,17,18,19,20]  }  
# var = pd.DataFrame(d)
# print(var)
# print(var["p"][3])

# list=[[1,2,3,4,5],[6,7,8,9,10]]
# var=pd.DataFrame(list)
# print(var)

sr={"s":pd.Series([1,2,3,4,5]),"r":pd.Series([6,7,8,9,10])}
var=pd.DataFrame(sr)
print(var)
