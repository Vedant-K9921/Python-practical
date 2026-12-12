import numpy as np

# 4 Students (rows) x 3 Subjects: [Math, Science, English]
marks = np.array([
    [85, 90, 78],  # Student 0
    [72, 88, 91],  # Student 1
    [95, 94, 89],  # Student 2
    [60, 65, 70]   # Student 3
])

# --- 1. Array Properties ---
print("Shape (Students, Subjects):", marks.shape)  # (4, 3)
print("Dimensions:", marks.ndim)                   # 2
print("Total entries:", marks.size)                # 12

# --- 2. Indexing & Slicing ---
print("\nStudent 0's marks:", marks[0])             # [85 90 78]
print("Student 2's Science mark:", marks[2, 1])     # 94
print("All Math marks (col 0):", marks[:, 0])       # [85 72 95 60]
print("First 2 students, last 2 subjects:\n", marks[:2, 1:])

# --- 3. Calculations Along Axes ---
# axis=1 computes across columns (per student)
student_totals = np.sum(marks, axis=1)
student_avgs = np.mean(marks, axis=1)

# axis=0 computes down rows (per subject)
subject_avgs = np.mean(marks, axis=0)
subject_max = np.max(marks, axis=0)

print("\nTotal marks per student:", student_totals)
print("Average per student:", np.round(student_avgs, 2))
print("Average per subject:", np.round(subject_avgs, 2))
print("Highest mark per subject:", subject_max)

# --- 4. Filtering & Conditions ---
# Find marks above 90
high_scores = marks[marks > 90]
print("\nAll scores > 90:", high_scores)

# Check which students passed all subjects (>= 70)
passed_all = np.all(marks >= 70, axis=1)
print("Passed all subjects:", passed_all)  # [ True  True  True False]

# --- 5. Updating & Broadcasting ---
# Give 5 bonus marks to Student 3 in English
marks[3, 2] += 5

# Add grace marks [2, 1, 0] to every student across the 3 subjects
updated_marks = marks + np.array([2, 1, 0])
print("\nMarks after grace points:\n", updated_marks)
