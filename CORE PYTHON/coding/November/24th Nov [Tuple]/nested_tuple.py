#the tuple inside the tuple is called as nested tuple
#there are 3 types 1D,2D,3D

t=(10,20,(1.1,1.2,('a','b'),1.3),30)
print(t)
print(t[2][3])
print(t[2][0])
print(t[2][2][0])
print(t[2][2][1])
print(t[2][2])

# (10, 20, (1.1, 1.2, ('a', 'b'), 1.3), 30)
# 1.3
# 1.1
# a
# b
# ('a', 'b')