def main():
    students_file = "students.txt"
    scores_file = "scores.txt"
    output_file = "grades.txt"
    
    students = readStudents(students_file)
    scores = readScores(scores_file)
    grades = calculateGrades(students, scores)
    writeGrades(output_file, grades)

def readStudents(filename):
    students = []
    with open(filename) as f:
        next(f)
        for line in f:
            student_id, name = line.split(",")
            students.append((student_id.strip(), name.strip()))
    return students
    
def readScores(filename):
    scores = {}
    with open(filename) as f:
        next(f)
        for line in f:
            student_id, assignment, score = line.split(",")
            score = float(score)
            if student_id not in scores:
                scores[student_id] = []
            scores[student_id].append(score)
    return scores

def calculateGrades(students, scores):
    grades = [["Student ID", "Name", "Total Scores", "Sum of All Scores", "Score Average"]]
    for student_id, name in students:
        student_scores = scores.get(student_id)
        total_scores = len(student_scores)
        sum_scores = sum(student_scores)
        avg_score = round(sum_scores / total_scores, 1)
        
        calculate_grade = [student_id, name, str(total_scores), str(sum_scores), str(avg_score)]
        grades.append(calculate_grade)
    return grades

def writeGrades(filename, grades):
    with open(filename, "w") as f:
        for row in grades:
            line = ",".join(row)
            if "\n" not in line:
                line = line + "\n"
            else:
                line
            f.write(line)
        
if __name__ == "__main__":
    main()