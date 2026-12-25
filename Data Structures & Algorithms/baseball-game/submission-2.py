class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ops = {'+', 'D', 'C'}
        res = []

        for char in operations:
                match char:
                    case '+':
                        res.append(int(res[-1] + res[-2]))
                    
                    case 'D':
                        res.append(int(res[-1] * 2))

                    case 'C':
                        res.pop()
                    
                    case _:
                        res.append(int(char))

        return sum(res)