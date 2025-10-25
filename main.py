students = ["Stud3", "Stud2", "Stud1"]
studentRollName = "Stud1"
students.sort()

def getroll(name):
    for i in range(len(students)):
        if students[i] == name:
            return i + 1
    return -1

def getroll2(name):
    left = 0
    right = len(students) - 1
    mid = (left + right) // 2
    while left <= right:
        mid = (left + right) // 2
        if students[mid] == name:
            return mid + 1
        elif students[mid] < name:
            left = mid + 1
        else:
            right = mid - 1
    return -1

print(getroll(studentRollName))
print(getroll2(studentRollName))