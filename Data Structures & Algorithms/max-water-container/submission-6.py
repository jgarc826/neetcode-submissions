class Solution:
    def maxArea(self, heights: List[int]) -> int:

        # width is the index of bar 2 - index of bar 1
        # height is minimum of the heights of the two bars

        i = 0
        j = len(heights) - 1
        max_area = 0
        while i < j:
            width = j - i
            min_height = min(heights[j],heights[i])
            area = width * min_height
            if area > max_area:
                max_area = area
            
            if heights[i] <= heights[j]:
                i += 1
            elif heights[i] > heights[j]:
                j -=1
        return max_area

            


        
        
