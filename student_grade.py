def log_error(message):
    """Logs an Error message to error.log."""
    with open ('error.log', 'a') as error_file:
        error_file.write(message + '\n')

FILE_NAME = "grades.txt"
def add_student_grade():
    try:
        name=input("Enter student name:").strip()
        if not name:
            print("Error: Name cannot be empty!")
            return
        # Get grade with validation
        grade_input = input("Enter grade (0-100): ").strip()
        grade = float(grade_input)
        if grade < 0 or grade > 100:
            print("Error: Grade must be between 0 and 100")
            return
        # Append to File
        with open ("grades.txt", "a") as file:
            file.write(f"{name}:{grade} \n")
            print(f'Grade added successfully for {name}!')
    except ValueError:
        print("Error: Please enter a valid number for the grade!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
# View All Student grades
def view_student_grades():
    """Displays all students grades."""
    with open("grades.txt","r") as file:
        lines = file.readlines()
        if not lines:
            print("No grades found in the file.")
            return
    print("\nStudent Grades:")
    for line in lines:
        name, grade = line.strip().split(':')
        print(f"{name} : {grade}")
# Calculate and Display the class average
def calculate_class_average():
    """Calculates and display the class average."""
    try:
        with open("grades.txt", "r") as file:
            lines = file.readlines()
            if not lines:
                print("No grades available to calculate average.")
                return
            total = 0
            count = 0
            for line in lines:
                line= line.strip()
                if line:   
                    try:
                        grade = float(line.strip().split(":")[1])
                        total += grade
                        count += 1
                    except ValueError:
                        continue
                    if count ==0:
                        print("No Valid grade found to calculate average")
                        return
                    average = total / count
                    print(f"\nClass Average: {average:.2f}\n")
                    print(f"total student {count}")
    except FileNotFoundError:
                    print("No grades file found. Please add students first.\n")
    except ZeroDivisionError as e:
                    print("Cannot Calculate average no student in the file")
# Error Handling
def main():
    while True:
        print("\nStudent Grade Manager")
        print("1. Add new student grade")
        print("2. View all grades")
        print("3. Calculate class average")
        print("4. Exit")
        try:
            choice = input("Enter your choice: ")
            if choice == '1':
                add_student_grade()
            elif choice == '2':
                view_student_grades()
            elif choice == '3':
                calculate_class_average()
            elif choice == '4':
                print("Exiting the program.")
                break
            else:
                print("Invalid choice. Please select a valid option.")
        except Exception as e:
            print(f"An Error Occurred: {e}")
if __name__ == "__main__":
    main()  








