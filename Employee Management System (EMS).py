# Employee Management System (EMS)

# Step 1 - Data Storage (Sample Data)
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000}
}

# Step 2 - Menu System
def main_menu():
    while True:
        print("\n====== Employee Management System ======")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("\nThank you for using Employee Management System. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please enter a valid option.")


# Step 3 - Add Employee
def add_employee():
    try:
        emp_id = int(input("\nEnter Employee ID: "))
        
        if emp_id in employees:
            print("Employee ID already exists. Please enter a unique ID.")
            return
        
        name = input("Enter Employee Name: ")
        age = int(input("Enter Employee Age: "))
        department = input("Enter Employee Department: ")
        salary = float(input("Enter Employee Salary: "))
        
        employees[emp_id] = {
            'name': name,
            'age': age,
            'department': department,
            'salary': salary
        }
        
        print("\nEmployee added successfully!")
    
    except ValueError:
        print("\nInvalid input! Please enter valid numeric values for ID, Age, and Salary.")


# Step 4 - View All Employees
def view_employees():
    if not employees:
        print("\nNo employees available.")
        return
    
    print("\n---------------- Employee List ----------------")
    print(f"{'ID':<6}{'Name':<15}{'Age':<6}{'Department':<15}{'Salary':<10}")
    print("-" * 52)
    
    for emp_id, details in employees.items():
        print(f"{emp_id:<6}{details['name']:<15}{details['age']:<6}{details['department']:<15}{details['salary']:<10}")
    print("-" * 52)


# Step 5 - Search Employee
def search_employee():
    try:
        emp_id = int(input("\nEnter Employee ID to search: "))
        
        if emp_id in employees:
            emp = employees[emp_id]
            print("\nEmployee Found:")
            print(f"Name       : {emp['name']}")
            print(f"Age        : {emp['age']}")
            print(f"Department : {emp['department']}")
            print(f"Salary     : {emp['salary']}")
        else:
            print("\nEmployee not found.")
    
    except ValueError:
        print("\nInvalid input! Please enter a valid numeric Employee ID.")


# Program Execution
if __name__ == "__main__":
    main_menu()
