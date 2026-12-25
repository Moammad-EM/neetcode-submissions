class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ops = {'+', 'D', 'C'}
        res = []

        for char in operations:
            if char in ops:
                match char:
                    case '+':
                        try:
                            res.append(int(res[-1] + res[-2]))
                        except:
                            ...
                    
                    case 'D':
                        try:
                            res.append(int(res[-1] * 2))
                        except:
                            ...
                    
                    case 'C':
                        try:
                            res.pop()
                        except:
                            ...

            else:
                res.append(int(char))
        return sum(res)