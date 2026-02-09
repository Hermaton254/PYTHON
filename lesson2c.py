# python dictionary 
person={
    "firstname" : "HERMATON",
    "lastname" : "Isabu",
    "age "   :25,
    "colors" :["blue" , "green"] ,
    "salary"  :5000
}

# show output 
print(person)
# print age 
print(person["age "])
# print salary 
print(person["salary"])

# add a new key value 
person["passport"]="B008Hn"
# show output
print(person)

# change age to 34

person["age "]= 34
# show output 
print(person) 
# delete lastname 
del person["lastname"]
# show output 
print(person)