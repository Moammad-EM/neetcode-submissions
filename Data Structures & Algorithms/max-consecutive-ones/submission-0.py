class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        counter = 0
        most = 0
        for num in nums:
            if num != 1:
                counter = 0
            else:
                counter += 1
            
            most = max(most, counter)
        return most
