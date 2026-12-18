class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        opposite = {'[':']', '{':'}', '(':')'}

        for c in s:
            if c in opposite.keys():
                stack.append(c)
            else:
                if len(stack) > 0 and c == opposite[stack[-1]]:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0