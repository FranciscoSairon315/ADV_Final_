#Updated Format Enrollment Summary
print("=== Enrollment System ==")

full_name = input("Enter your full name: ")
address = input("Enter your address: ")
age = input("Enter your age: ")

print("\nAvailable Courses: ")

print("1.BSIT")
print("2.BSBA")
print("3.BSN")

course = {
	"1": "BSIT",
	"2": "BSBA",
	"3": "BSN"
}

subjects = int(input("Enter number of subject: "))

rate_per_subject = 900
total_payment = subjects * rate_per_subject

print("\n== Enrollment Summary")

print(f"Full Name: {full_name}")
print(f"Course: {course}")
print(f"Total Payment: {total_payment}")


