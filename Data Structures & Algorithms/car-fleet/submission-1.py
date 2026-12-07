class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        ans = 0
        queue = []
        stack = [0]
        for i in range(len(position)):
            queue.append((position[i], speed[i]))
        
        queue.sort(reverse=True)
        length = len(position)
        
        for tup in queue:
            temp = target - tup[0]
            el = temp/tup[1]
            if el > stack[-1]:
                stack.append(el)
        ans = len(stack) - 1
        

        return ans

        
