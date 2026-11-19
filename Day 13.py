d={"name":"Ravi"}

d["age"]=17

d["name"]="Ravindra"

print(d)


a={"x":1,"y":2}

b={"y":20,"z":30}

a.update(b)

print(a)


#Delete:pop() and del

d={"a":1,"b":2,"c":3,"d":4}

# Using pop()
x=d.pop("b")

#using del
del d["c"]

print(d)
print(x)

d={"a":1,"b":2}

print("a" in d)

print(2 in d)

print(2 in d.values())


#Looping over keys


#Item iteration on key and value together


d={"a":1,"b":2,"c":3}

for k,v in d.items():

    print(k,v)





