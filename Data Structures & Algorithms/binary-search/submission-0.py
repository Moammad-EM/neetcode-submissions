class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, mid, r = 0, None, len(nums) - 1
        while l <= r:
            mid = l + (r - l) // 2
            print(l,mid, r)
            if nums[mid] > target:
                r = mid - 1
                continue

            if nums[mid] < target:
                l = mid + 1
                continue

            elif nums[mid] == target:
                return mid
        
        return -1