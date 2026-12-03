class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        students_count = Counter(students)
        for sandwich in sandwiches:
            if students_count[sandwich] == 0:
                break
            students_count[sandwich] -= 1
        return sum(students_count.values())
        