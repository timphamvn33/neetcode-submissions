class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = [-s for s in stones]
        heapq.heapify(max_heap)
        while len(max_heap) > 1:
            first = -heapq.heappop(max_heap)
            sec = -heapq.heappop(max_heap)

            if first != sec:
                heapq.heappush(max_heap, -(first-sec))
        return -max_heap[0] if max_heap else 0
