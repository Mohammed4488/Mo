aray = ["1","2","3","4","5"]
temp = aray[0:2]
aray[0:2] = aray[3:5]
aray[3:5] = temp
print(aray)
