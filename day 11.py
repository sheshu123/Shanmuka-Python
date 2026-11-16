#namedtuple

from collections import namedtuple

point=namedtuple("point",["x","y"])

p=point(10,20)

print(p.x,p.y)

print(p)

#Enumerate-index and value

colors=("red","green","blue")

for i,c in enumerate(colors):
    print(i,c)


#zip--pair two tuples

names=("Ravi","Sita")

marks=(80,90)

for n,m in zip(names,marks):
    print(n,m)


#Tuple of tuples --a grid

grid=((1,2,3),(4,5,6))
total=0
for row in grid:
    for x in row:
        total=total+x    
print("Total:",total)

