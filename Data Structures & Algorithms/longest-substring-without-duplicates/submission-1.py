class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r, longest = 0, 0, 0
        while r < len(s):
            while s[r] in s[l:r]:
                l += 1
            else:
                r += 1
            longest = max(longest, r - l)
        return longest