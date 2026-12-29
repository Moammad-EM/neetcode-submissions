class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        max_l, max_r = height[0], height[n - 1]
        l, r = 0, n - 1
        total = 0

        while l < r and height:
            if max_l <= max_r: # Increase the left hand side
                if height[l] <= max_l:
                    total += max_l - height[l]
                else:
                    max_l = height[l]
                    continue

                l += 1

            else: # Increase the right hand side
                if height[r] <= max_r:
                    total += max_r - height[r]
                else:
                    max_r = height[r]
                    continue
                                    
                r -= 1

        return total