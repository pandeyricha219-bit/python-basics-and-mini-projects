student_dict = []
   

num= int(input("enter the number of student: "))
for i in range(num):
    n = input("name:")
    a= int(input("age: "))
    I= int(input("id:"))
    g= input("grade: ")
    person = {
        "name" : n,
        "age": a,
        "id" :I ,
        "grade"  : g
        }  
    student_dict.append(person)     
print(student_dict)
