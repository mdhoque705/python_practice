person = {
    "name": "Md Mubassirul Hoque",
    "Age": 23,
    "City":"New York"
}

# Exercise 1
print (person["name"])
print(person["City"])

# Exercise 2 
person["Age"]=24
person["Profession"] = "Self Employed"

print (person)

#Exercise 3
for keys in person:
    print(keys)

#Exercise 4
for keys in person:
    print(person[keys])

#Exercise 5
for keys, values in person.items():
    print(keys, values)

#Exercise 6
cars={"Brand":"Chevrolet",
      "Model":"Equinox",
      "Year":2013}

print(cars["Model"])
cars["Year"] = 2025
cars["color"] = "Red"

for keys, values in cars.items():
    print(keys,values)

#Exercise 7 
student= {"name": "Md Mubassirul Hoque",
          "marks":92,
          "Grade": "A"}

print(student["marks"])

student["Grade"]= "A-"

for keys, values in student.items():
    print(keys, values)
