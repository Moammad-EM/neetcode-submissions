class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height ) - 1
        left_max, right_max = height[l], height[r]
        total = 0

        while l < r and height:
            if left_max <= right_max: # Increase the left hand side
                if height[l] <= left_max:
                    total += left_max - height[l]
                    l += 1
                else:
                    left_max = height[l]


            else: # Increase the right hand side
                if height[r] <= right_max:
                    total += right_max - height[r]
                    r -= 1
                else:
                    right_max = height[r]


        return total