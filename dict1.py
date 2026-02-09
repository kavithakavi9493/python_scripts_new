d1={}
print(d1)

d1={"name":"kavi","id":5441,"age":25}
print(d1)

print(d1["id"])

d1.update({"domain":["devops","test","developer"]})

print(d1["domain"])

print(d1["domain"][2])

d1.update({"location": {"workspace":"bangalore","home":"vijaynagar"}})
print(d1)


print(d1["location"]["home"])



print("keys and values")


for k,v in d1.items():
    print(k,v)

print("*** keys")
for w in d1.keys():
    print(w)

print("*** values")
for w in d1.values():
    print(w)




if "kavi" in d1.values():
    print("found")
else:
    print("not found")




#d1.popitem()
print(d1)


#d1.pop("id")
print(d1)

d2=d1
print(d2)


