def line():
    print("=" * 30)

def gpa_calc(credit_pair):
    gpa_sum = 0
    credit_sum = 0
    for index in range(len(credit_pair)):
        gpa_sum += credit_pair[index][0] * credit_pair[index][1]
        credit_sum += credit_pair[index][0]

    average = (gpa_sum/credit_sum)
    average *= 1000
    average = int(average)
    average = float(average)
    average *= 0.001
    return(average)

print("Credit Based  GPA Calculator")
line()

class_num = input("How many classes did you take this semester? ")
grade_credits = []

for class_num in range(int(class_num)):
    line()
    print(f"Class #{class_num + 1}:")
    raw_data = input("Num of credits (Followed by a space) and grade for the Class: ")
    credits_str, grade_str = raw_data.split()
    print(f"Credits: {credits_str}, Grade: {grade_str}")
    credits = int(credits_str)
    grade = int(grade_str)
    grade_credits.append([credits,grade])

line()
print("Your GPA is (0-100):", gpa_calc(grade_credits))