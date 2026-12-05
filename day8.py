# Exercise 1
members = [
    {"name":"Md Mubassirul Hoque", "Age":23},
    {"name":"Maliha Anzum", "Age":20},
    {"name":"Fatema Jinnath", "Age":53}
]

print(members[0]["name"])
print(members[1]["Age"])

# Exercise 2
for eachmember in members:
    print(eachmember["name"])

# Exercise 3 
for eachmember in members:
    print(eachmember["name"],eachmember["Age"])

# Exercise 4 
members.append({"name": "Md", "Age":55})
for eachmember in members:
    print(eachmember["name"])

# Exercise 5 
cars= [
    {"brand":"Honda","Model":"Civic"},
    {"brand":"Toyota","Model":"Rav4"},
    {"brand":"Chevrolet","Model":"Equinox"}
]

for eachcar in cars:
    print(eachcar["brand"],eachcar["Model"])

#Challenge

products= [
    {"name":"Iphone","Price":500},
    {"name":"Samsung","Price":1200}
]

for eachproduct in products:
    print(eachproduct["name"])

for eachproduct in products:
    print(eachproduct["Price"])

for eachproduct in products:
    print(eachproduct["name"],eachproduct["Price"])