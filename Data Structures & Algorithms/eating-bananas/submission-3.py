class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:


        max_p = max(piles)
        left, right = 1, max_p
        result = -1
        while left <= right:
            mid = (left + right) //2
            total = 0
            for p in piles:
                total += (mid+p -1) // mid
            if total > h:
                left = mid + 1
            else:
                right = mid -1
                result = mid
        return result
                








        

