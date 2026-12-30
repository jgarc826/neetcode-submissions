class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0

        for index,height in enumerate(heights):
            start = index
            while stack and stack[-1][1] > height:
                top_index, top_height = stack.pop()
                area = (index - top_index) * top_height
                max_area = max(max_area, area)
                start = top_index
            stack.append([start,height])
        for index,height in stack:
           width = len(heights) - index
           area = width * height 
           if area > max_area:
            max_area = area
        
        return max_area
            
            



