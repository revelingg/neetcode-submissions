class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if not nums:
            return 0
        nums.sort()
        longest = 1
        current_streak = 1

        for i in range(1, len(nums)):
            #ignore duplicates
            if nums[i] == nums[i-1]:
                continue 
            
            #if consecutive increase the streak

            if nums[i] == nums[i-1] + 1:
                current_streak +=1
            else:
                #reset the streak
                longest = max(longest,current_streak)
                current_streak = 1
        
        return max(longest,current_streak)