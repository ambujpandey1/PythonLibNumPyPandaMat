#  airthmatic oberation
import pandas as pd
# d={'A':[1,2,3,4,5,6],"B":[7,8,9,10,11,11]}
# var = pd.DataFrame(d)
# print(var)
# var["c"]=var["A"]+var["B"]
# print(var)
# var["c"]=var["A"]/var["B"]
# print(var)


d={'A':[10,20,30,40],"B":[15,16,17,18]}
var = pd.DataFrame(d)
print(var)
var["Python"]= var["A"] <=20
var["Python1"]= var["B"] >=16
print(var)