from random import randrange


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def k_closest(start: int, end: int, k: int):
            if end - start + 1 <= 1:
                return


            # We do a swap so we can iterate from start to end - 1 
            # without needing a condition to skip the pivot index in the loop
            pivot_idx = randrange(start, end + 1)
            points[end], points[pivot_idx] = points[pivot_idx], points[end]
            pivot = points[end]

            left = start
            for i in range(start, end):
                # Using <=/lte or lt/< differs on whether we want to assume our group is 
                # usually undercut or overcut when there are repeated points
                if points[i][1] <= pivot[1]:
                    points[i], points[left] = points[left], points[i]
                    left += 1
            points[end], points[left] = points[left], points[end]

            if left - start + 1 == k:
                return
            elif left - start + 1 < k:
                return k_closest(left + 1, end, k - (left - start + 1))
            else:
                return k_closest(start, left - 1, k)

        points = [[point, point[0] ** 2 + point[1] ** 2] for point in points]
        k_closest(0, len(points) - 1, k)
        return [point[0] for point in points[:k]]
