class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        opposite = {'[':']', '{':'}', '(':')'}

        for c in s:
            if c in opposite:
                stack.append(c)
            else:
                if stack and c == opposite[stack[-1]]:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0