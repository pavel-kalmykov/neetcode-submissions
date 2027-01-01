import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        points = [(point[0] ** 2 + point[1] ** 2, point) for point in points]
        pq = []

        for i in range(k):
            heapq.heappush_max(pq, points[i])

        for i in range(k, len(points)):
            heapq.heappush_max(pq, points[i])
            heapq.heappop_max(pq)

        return [tup[1] for tup in pq]
