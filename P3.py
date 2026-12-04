class AttendanceError(Exception):
    pass

try:
    attendance = int(input("Enter attendance percentage: "))

    if attendance < 75:
        raise AttendanceError("Attendance is below 75%")

    print("Student is eligible for examination")

except AttendanceError as e:
    print("User Defined Exception:", e)

except ValueError:
    print("Please enter a valid number")

finally:
    print("Program execution completed")
