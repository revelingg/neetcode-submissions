class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0 , len(heights) - 1
        capacity = 0 

        while l < r: 
            width = r - l
            current_height = min(heights[l], heights[r])
            capacity = max(capacity, current_height * width)

            if heights[l] < heights[r]:
                l +=1
            else:
                r -= 1

        return capacity