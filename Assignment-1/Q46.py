# Assignment 1 - Question 46
# Student: Jai Joshi | Roll No.: 250000101039
# B.Tech CSE, 2nd Year, Section A
# Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

total = 0
for i in range(1, 6):
    marks = float(input("Enter marks of subject " + str(i) + ": "))
    total = total + marks
print("Total marks =", total)
