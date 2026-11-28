Todo_list=[]
n=5
while (n!=4):
    n = int(input("Enter 1.add 2.remove  3.check  4 .exit "))  #why this line is not excuted
  
    if n>4 or n<1:
        print(" invalid choice :")
        continue
    else:
        
        if n==1:
            item = input("enter the item you want to add :") 
            Todo_list.append(item)
        elif n==2:
            item1 =  input("enter the item you want to remove :")  
            if item1 in Todo_list:
                 Todo_list.remove(item1) 
            else:
                print("this item is not in the list")     
        elif n==3:
            print(f" your To-do list is :{Todo_list}")   
        else :
            print("---EXIT----")
            break     
    