student_dict = {}
num= int(input("enter the number of student: "))
for i in range(num):
    n = input("name:")
    a= int(input("age: "))
    I= int(input("id:"))
    g= input("grade: ")
    student_dict[I]  ={  
        "name" : n,
        "age": a,
        "grade"  : g
        }  
        
print(student_dict)
