class Solution:
    def remove_heap(self, heap, val):
        if val not in heap:
            return heap  

        idx = heap.index(val)
        heap[idx] = heap[-1]  
        heap.pop()            

        if idx < len(heap):
            heapq.heapify_max(heap)  

        return heap

    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0
        ans = []
        max_heap = []
        for i in range((len(nums))):
            heapq.heappush_max(max_heap, (nums[i], i))
            if i - l  == k - 1:
                while max_heap and l > max_heap[0][1]:
                    heapq.heappop_max(max_heap)
                
                ans.append(max_heap[0][0])
                l += 1
            
        
        return ans
                