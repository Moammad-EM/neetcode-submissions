class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        opposite = {'[':']', '{':'}', '(':')'}

        for c in s:
            if c in opposite.keys():
                stack.append(c)
            else:
                if len(stack) > 0 and c == opposite[stack[len(stack) - 1]]:
                    stack.pop()
                else:
                    return False
        if len(stack) == 0: 
            return True
        else:
            return False
        