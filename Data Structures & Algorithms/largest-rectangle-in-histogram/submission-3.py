class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        l = len(heights)
        left = []
        right = []
        stack = []

        # Find left boundaries
        for i in range(l):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()

            if stack:
                left.append(stack[-1] + 1)
            else:
                left.append(0)

            stack.append(i)

        stack = []

        # Find right boundaries
        for i in range(l - 1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()

            if stack:
                right.append(stack[-1] - 1)
            else:
                right.append(l - 1)

            stack.append(i)

        right.reverse()

        # Calculate maximum area
        m = 0
        for i in range(l):
            temp = (right[i] - left[i] + 1) * heights[i]
            m = max(m, temp)

        return m