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


#Nested Dictionaries

school={"ravi":{"maths":90,"cs":95},"sita":{"maths":80,"cs":99}}

print(school["ravi"]["cs"])

print(school["sita"]["cs"])

school["ravi"]["maths"]=100

print(school["ravi"])

#Dictionary Comprehension

l=[11,12]
for x in l:
    if x%2==0:
        print("even",x)




# print([f"{x} even" for x in [11,12] if x%2==0])


count=10

name="Ravi"

print(globals()["count"])

print("name" in globals())













