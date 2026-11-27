numbers = [10,20,30,40,50]
for num in numbers:
    print(num)

    students={
        "name":"Rohita",
        "branch":"CSE",
        "marks":85,
        "year":2

    }

    for key , value in students.items():
        print(key ,":" , value)

def check_pass_fail(student):
        if student["marks"] >= 40:
            return ("Pass")
        else:
            return ("Fail") 
        
students=[
    {"name":"Rohita","marks":98},
    {"name":"Rahul","marks":85},
    {"name": "Anjali", "marks": 32}
]
students.append({"name":"Priya","marks":75})


total = 0
for student in students:

    total+=student["marks"]
    print(student["name"]+" : "+str(student["marks"])+ " - " + check_pass_fail(student))

print("Total marks:",total)
average=total/len(students)
print("Average marks : ",round(average,2))

for student in students:
    if student["marks"]>=80:
        print(student["name"] + " : "+ str(student["marks"]))