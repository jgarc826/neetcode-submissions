class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = []
        suffix = []
        max_val = 0
        for x in height:
            if x > max_val:
                max_val = x
            prefix.append(max_val)
        max_val = 0
        for x in reversed(height):
            if x > max_val:
                max_val = x
            suffix.append(max_val)
        suffix.reverse()
        output_of_water = 0
        for x in range(len(height)):
            output_of_water += min(prefix[x],suffix[x]) - height[x]
        return output_of_water