def get_grade(marks):
    if 75 <= marks <= 100:
        return "A"
    elif 65 <= marks <= 74:
        return "B"
    elif 55 <= marks <= 64:
        return "C"
    elif 35 <= marks <= 54:
        return "S"
    elif 0 <= marks <= 34:
        return "F"
    else:
        return None

def main():
    try:
        marks = int(input("Enter your marks (0-100): "))
        grade = get_grade(marks)
        if grade is not None:
            print(f"Your grade is: {grade}")
        else:
            print("Invalid marks. Please enter a number between 0 and 100.")
    except ValueError:
        print("Invalid input. Please enter a numeric value.")

if __name__ == "__main__":
    main()