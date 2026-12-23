def student_result(name, grades):
    average = sum(grades) / len(grades)
    return f"{name}ning o'rtacha bahosi: {average}"

print(student_result("Ali", [5, 4, 3, 5])) 