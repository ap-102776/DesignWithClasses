# Anthony Perrine
# Dr. Giles
# CIT-104

# Program designed to list studnets names and test scores.

import random


class Student(object):
# Set up the class with the name and score of the student.
    def __init__(self, name, score):
        self.name = name
        self.scores = []

        for count in range(score):
            self.scores.append(int(input("Enter score for " + name + ": ")))
    # Get the name of the student.
    def get_name(self):
        return self.name
    # Get the score of the student.
    def set_score(self, i, score):
        self.scores[i - 1] = score
    
    def get_scores(self, i):
        return self.scores[i - 1]
    # Get the average score of the student.
    def get_average(self):
        return sum(self.scores) / len(self.scores)
    # Get the highest score of the student.
    def get_highest(self):
        return max(self.scores)
    # Get the lowest score of the student.
    def get_lowest(self):
        return min(self.scores)
    # Return the string representation of the student.
    def __str__(self):
        return "Name: " + self.name + "\nScores: " + str(self.scores) + "\nAverage: " + str(self.get_average()) + "\nHighest Score: " + str(self.get_highest()) + "\nLowest Score: " + str(self.get_lowest())

    # Compare two students for equality.
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.name == other.name
    # Compare two students for less than.
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.name < other.name
    # Compare two students for greater than or equal to.
    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.name >= other.name
  
def main():
        # Create a list to hold the students.
        students = []
        # Get the number of students.
        num_students = int(input("Enter the number of students: "))
        # Get the name and score for each student.
        for count in range(num_students):
            name = input("Enter name for student " + str(count + 1) + ": ")
            score = int(input("Enter number of scores for " + name + ": "))
            students.append(Student(name, score))
        # Print the information for each student.
        for student in students:
            print(student)

        # Compare the first two students in the list.
        if len(students) >= 2:
            print(students[0] == students[1])
            print(students[0] < students[1])
            print(students[0] >= students[1])
# Demonstrate sorting a list of students.
def sort_demo():
    names = ["John", "Alice", "Bob", "Diana", "Charlie", "Frank"]
    students = []
    for name in names:
        s= Student(name, 0)
        s.scores.append(80)
        s.scores.append(80)
        students.append(s)
    # Shuffle the list of students and print the shuffled list.
    random.shuffle(students)
    print ("Shuffled Students:")
    for s in students:
        print (s)
        print ()
    # Sort the list of students and print the sorted list.
    students.sort()
    print ("Sorted Students:")
    for s in students:
        print (s)
        print ()

# Main function to demonstrate the functionality.
if __name__ == "__main__":
    main()
    sort_demo()