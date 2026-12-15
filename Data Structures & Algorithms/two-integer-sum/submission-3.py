class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        noted = defaultdict(list)

        for i, n in enumerate(nums):
            diff = target - n 

            if diff in noted:
                return [noted[diff], i]
            
            noted[n] = i