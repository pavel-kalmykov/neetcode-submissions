class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        remaining_students = len(students)
        students_count = Counter(students)
        for sandwich in sandwiches:
            if students_count[sandwich] == 0:
                break
            students_count[sandwich] -= 1
            remaining_students -= 1 
        return remaining_students
