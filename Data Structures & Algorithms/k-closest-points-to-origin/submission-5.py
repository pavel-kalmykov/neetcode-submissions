import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        points = [(point[0] ** 2 + point[1] ** 2, i, point) for i, point in enumerate(points)]
        pq = points[:k]
        heapq.heapify_max(pq)

        for point in points[k:]:
            if point[0] < pq[0][0]:
                heapq.heapreplace_max(pq, point)

        return [tup[2] for tup in pq]
