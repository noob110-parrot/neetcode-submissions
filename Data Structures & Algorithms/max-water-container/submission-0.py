class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0 
        right = len(heights)-1
        maxvolume = 0
        while left < right:
            maxvolume = max((right-left)*min(heights[left],heights[right]),maxvolume)
            if heights[left] > heights[right]:
                right -= 1
            else :
                left += 1
        return maxvolume


        
            

            
        