class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # (28, 0) - 0
        # (40, 1) - 0
        # (40,1) (35, 2) -  2 - 1
        # (40,1) (36, 3) - 3 - 1
        # (40,1) (36, 3) (30, 4) -  4 - 3
        # (40,1) (38, 5) -  5 - 1
        # 30 - 1
        temperatures.reverse()
        res = []
        stack = []
        for i in range(len(temperatures)):
            while len(stack) > 0 and  temperatures[i] >= stack[-1][0]:
                stack.pop()
                
            
            if len(stack) == 0:
                res.append(0)
            else:
                res.append(i - stack[-1][1])
            stack.append((temperatures[i], i))
            
            
        res.reverse()
        return res









