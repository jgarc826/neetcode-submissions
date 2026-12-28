class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        i = 0
        j = len(heights) - 1

        while i < j:
            width = j - i
            print(width)
            area_for_pair = (width) * min(heights[i],heights[j])
            if maxArea < area_for_pair:
                maxArea = area_for_pair
                print(maxArea)
            if heights[i] < heights[j]:
                i += 1
            elif heights[i] > heights[j]:
                j -= 1
            else:
                i += 1
        
        return maxArea

            
        