students = ["Alice", "Lyla", "Poppy", "Eve", "Sophie"
]           

marks = {
    "Alice":  (85, 90, 78, 40, 30),
    "Lyla":  (92, 88, 95, 85, 80),
    "Poppy":  (78, 82, 80, 70, 75),
    "Eve":  (90, 95, 92, 88, 85),
    "Sophie":  (80, 85, 88, 90, 92)
}

subjects = ["Math", "Science", "English", "History", "Art"]


BONUS_POINTS = float(input("enter bonus points: "))

passing_mark = 40

def add_bonus(marks):
    bonus = (marks * BONUS_POINTS) / 100
    return min(marks + bonus, 100) 
     

def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"
    

def performance_level(grade):
       labels = {

       "A+": "Outstanding",

        "A": "Excellent",

        "B": "Good",

        "C": "Average",

        "D": "Needs Improvement",

        "F": "Fail"

}

       return labels[grade]                    
student_report = []

for student in students:
    original_marks = marks[student]

    bonus_marks = list(map(add_bonus, original_marks))
    
    failed_subjects = list(
        filter(lambda x: x < passing_mark, original_marks)
    )

    if len(failed_subjects) > 0:
        final_grade = "f"
        performance = "Failed"
    else:
        total = sum(bonus_marks)
        average = total / len(subjects)
        final_grade = get_grade(average)
        performance = performance_level(final_grade)
    total = sum(bonus_marks)
    average = total / len(subjects)
    student_report.append((
        student,
        original_marks,
        bonus_marks,
        total,
        average,
        final_grade,
        performance
      )
)
print("\n")
print("=" * 5
      95)
print("" * 32 + "STUDENT REPORT")
print("=" * 95)

for data in student_report:
    name, original, updated, total, average, grade, label = data
    print(f"/nStudent Name : {name}")
    print("-" * 95)
    for subject, old, new in zip(subjects, original, updated):
        status = "pass"
        if old < passing_mark:
            staus = "fail"
        print(
            f"{subject:<10} | "
            f"Original:{old:<6} | "
            f"After Bonus:{new:.2f} | "
            f"Status:{status}"
        )
    print("-" * 95)
    print(f"Total Marks             : {total:.2f}")
    print(f"Average Marks           : {total:.2f}")
    print(f"Final Grade         : {grade}")
    print(f"performance             : {label}")
    print("-" * 95)
