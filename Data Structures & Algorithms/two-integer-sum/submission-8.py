class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = defaultdict(list)

        for i, n in enumerate(nums):
            expect_num = target - n
            if expect_num in mp:
                return [mp[expect_num], i]
            else:

                mp[n] = i

            

        return []
             


        




















        # seen = {}

        # for i, value in enumerate(nums):
        #     result_check = target - value
        #     if result_check in seen:
        #         return [seen[result_check], i]
            
        #     seen[value] = i
        # return []


        
       

