#create a code for student grade
# mark_box = [10,30,40,60,75,85,95]
# for student in mark_box:
    # if student>=95:
    #  print("Grade:A++")
    # elif student>=85:
        # print("Grade:A")
    # elif student>=75:
            # print("Grade:B")
    # elif student>=60:
        #    print("Grade:c")
    # else:
                # print("fail")

students_marks = {"Rachit": 62,"Vaishnavi": 75,"Shalini": 83,"Amit": 23,"Neha": 45,"Rahul": 55,"Priya": 35,"Ankit": 88}
for student,marks in students_marks.items():
        if marks >=90:
            grade='A+'
        elif marks >=80:
            grade='A'
        elif marks >=70:
            grade= 'B'
        elif marks >=60:
             grade='C'
        else:
             grade= 'fail'  
        print(f"{student} scored {marks} and grade {grade}.")                