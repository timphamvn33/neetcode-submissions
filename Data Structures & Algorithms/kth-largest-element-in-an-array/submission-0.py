class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # max-heap
        result = 0
        max_heap = [-num for num in nums]
        heapq.heapify(max_heap)
        
        for _ in range(k):
            result = heapq.heappop(max_heap)
        return -result
        # max_heap = nums
        # result = 0
        # for num in nums:
        #     neg_num = -num
            
        #     heapq.heappush(max_heap, neg_num)
                
        # for _ in range(k):
        #     result = max_heap.pop()
        # return -result
            
