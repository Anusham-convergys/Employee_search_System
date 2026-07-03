with open ("employee.txt", "w") as file:
    
    file.write("Anusha -50000\n")
    file.write("Rahul -45000\n")
    file.write("Priya -70000\n")
    file.write("John -35000\n")
    file.write("Isha -60000\n")
    file.write("David -65000")
    
with open("employee.txt", "r") as file:
    data = file.read()
employeesdata = data.split("\n") 

Emp_Name =[]
Emp_salaries = []   
   
for employeesdata in employeesdata:
    parts = employeesdata.split("-")
    
    salary = int(parts[1].strip())
    Emp_salaries.append(salary)
    name = parts[0].strip()
    Emp_Name.append(name)
print(Emp_salaries)
print(Emp_Name)

search = input("Enter Employee Name: ").strip().lower()
found = False
for i in range(len(Emp_Name)):
  
 if search == Emp_Name[i].lower():
  found = True
  print("Employee Found")
  print("Name :", Emp_Name[i])
  print("Salary :", Emp_salaries[i])
  break
if found == False:
    print("Employee Not Found")
       
        
    

