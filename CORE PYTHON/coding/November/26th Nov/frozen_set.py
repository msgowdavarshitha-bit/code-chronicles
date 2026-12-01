f=frozenset([10,20,40,99,40,100])

print(f)

#NOTE:- frozen sets are fixed that is immutable that cannot be accessed,deleted,added
# print(f[0]) ------> TypeError: 'frozenset' object is not subscriptable
# print(f.add(10))
# print(f.remove(20))