import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        items = [(point[0] ** 2 + point[1] ** 2, i, point) for i, point in enumerate(points)]
        pq = items[:k]
        heapq.heapify_max(pq)

        for item in items[k:]:
            if item[0] < pq[0][0]:
                heapq.heapreplace_max(pq, item)

        return [p for _, _, p in pq]
