class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_volume, l, r = 0, 0, len(heights) - 1
        while l < r:
            new_volume = (r - l) * min(heights[l], heights[r])
            if new_volume > max_volume:
                max_volume = new_volume
            
            if heights[l] < heights[r]:
                l += 1
                continue
            
            else:
                r -= 1
                continue
            
        return max_volume