"""Student Record Management System
Demonstrates functions, exception handling and file handling.
"""

STUDENT_FILE = "students.txt"
ERROR_FILE = "error_log.txt"
SUBJECT_COUNT = 3


def log_error(description, error):
    """Append an error message and its description to the error log."""
    try:
        with open(ERROR_FILE, "a", encoding="utf-8") as file:
            file.write(f"{description} | {type(error).__name__}: {error}\n")
    except OSError as log_failure:
        # The log itself cannot be written, so report it on screen
        print(f"Could not write to {ERROR_FILE}: {log_failure}")


def get_name():
    """Ask for the student's name until a non-empty name is entered."""
    while True:
        try:
            name = input("Enter student name: ").strip()
            if not name:
                raise ValueError("Name cannot be empty")
            return name
        except ValueError as error:
            print(f"Error: {error}")
            log_error("Invalid student name", error)


def get_mark(subject_number):
    """Ask for one subject's mark until a number from 0 to 100 is entered."""
    while True:
        try:
            mark = float(input(f"Enter marks for subject {subject_number} (0-100): "))
            if not 0 <= mark <= 100:
                raise ValueError(f"Marks must be between 0 and 100, got {mark}")
            return mark
        except ValueError as error:
            print(f"Error: {error}")
            log_error(f"Invalid marks for subject {subject_number}", error)


def calculate_average(marks):
    """Return the average of a list of marks."""
    return sum(marks) / len(marks)


def add_student():
    """Accept a student's details and append them to the student file."""
    name = get_name()
    marks = [get_mark(number) for number in range(1, SUBJECT_COUNT + 1)]
    average = calculate_average(marks)

    marks_text = ", ".join(
        f"Subject {number}: {mark:g}" for number, mark in enumerate(marks, start=1)
    )

    try:
        # "a" mode adds to the end without deleting existing records
        with open(STUDENT_FILE, "a", encoding="utf-8") as file:
            file.write(f"Name: {name} | {marks_text} | Average: {average:.2f}\n")
        print("Record saved successfully.")
    except OSError as error:
        print(f"Error: could not save the record. {error}")
        log_error("Failed to write student record", error)


def display_file(filename, title, empty_message):
    """Read a text file and display its contents under a title."""
    print(f"\n----- {title} -----")
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
        print(content.strip() or empty_message)
    except FileNotFoundError as error:
        print(empty_message)
        log_error(f"{filename} not found", error)
    except (OSError, UnicodeDecodeError) as error:
        print(f"Error: could not read {filename}. {error}")
        log_error(f"Failed to read {filename}", error)


def display_students():
    """Display all student records."""
    display_file(STUDENT_FILE, "Student Records", "No student records found.")


def display_error_log():
    """Display all recorded errors."""
    display_file(ERROR_FILE, "Error Log", "No errors recorded.")


def main():
    print("Student Record Management System")
    try:
        while True:
            add_student()
            if input("\nAdd another student? (y/n): ").strip().lower() != "y":
                break
    except (EOFError, KeyboardInterrupt) as error:
        print("\nInput stopped by user.")
        log_error("Input interrupted", error)

    display_students()
    display_error_log()


if __name__ == "__main__":
    main()
