student = {}
num= int(input("enter the number of student: "))
for i in range(num):
    n = input("name:")
    a= int(input("age: "))
    I= int(input("id:"))
    g= input("grade: ")
    student[I]  ={  
        "name" : n,
        "age": a,
        "grade"  : g
        }  
        
print(student)
students = {}
num= int(input("enter the number of student: "))
for i in range(num):
    n = input("name:")
    a= int(input("age: "))
    I= int(input("id:"))
    g= input("grade: ")
    students[I]  ={  
        "name" : n,
        "age": a,
        "grade"  : g
        }  
        
print(students)
student=students.copy()
print(student)

