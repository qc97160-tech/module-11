def calc_total_average(exam1, exam2, exam3):
    total = exam1 + exam2 + exam3
    average = total / 3
    return total, average

last_name = input("Enter the student last name: ")
exam1 = float(input("Enter exam score 1: "))
exam2 = float(input("Enter exam score 2: "))
exam3 = float(input("Enter exam score 3: "))

total_points, average_score = calc_total_average(exam1, exam2, exam3)

print(f"Last name: {last_name}")
print(f"Total points: {total_points:.1f}")
print(f"Average score: {average_score:.2f}")
