try:
    marks = int(input("Enter student marks: "))

    assert marks >= 0, "Marks cannot be negative"
    assert marks <= 100, "Marks cannot exceed 100"

    if marks >= 40:
        print("Student has passed")
    else:
        print("Student has failed")

except AssertionError as e:
    print("Assertion Error:", e)

except ValueError:
    print("Please enter a valid number")