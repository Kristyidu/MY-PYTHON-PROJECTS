student_name = input("Enter your name\n")
student_score = float(input("Enter your score\n"))

student_bio = {
"name": student_name, 
"score": student_score
}
match student_bio:
	case{"name": student_name, "score": student_score} if student_score >= 70 and student_score <=100:
			print("student name", student_name)
			print("Grade: A")
	case{"name": student_name, "score": student_score} if student_score >= 60 and student_score <= 69:
			print("student name", student_name)
			print("Grade: B")	
	case _:
			print("Error")



