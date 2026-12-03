class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        students = deque(students)
        for sandwich in sandwiches:
            students_count = len(students)
            while students_count > 0:
                student = students.popleft()
                if student == sandwich:
                    break
                students_count -= 1
                students.append(student)
            if students_count == 0:
                return len(students)
        return 0
        