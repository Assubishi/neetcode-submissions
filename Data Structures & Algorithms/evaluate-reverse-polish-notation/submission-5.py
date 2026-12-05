class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ar = []
        for c in tokens:
            if c == '+':
                temp = ar[-2] + ar[-1]
                ar.pop()
                ar.pop()
                ar.append(temp)
            elif c == '-':
                temp = ar[-2] - ar[-1]
                ar.pop()
                ar.pop()
                ar.append(temp)
            elif c == '*':
                temp = ar[-2] * ar[-1]
                ar.pop()
                ar.pop()
                ar.append(temp)
            elif c == '/':
                temp = int(ar[-2] / ar[-1])
                ar.pop()
                ar.pop()
                ar.append(temp)
            else:
                ar.append(int(c))
        
        return ar[0] 