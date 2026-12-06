class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dictionary = {}

        for num in nums:
            if num not in dictionary:
                dictionary[num] = True
        
        for num in nums:
            prev_number = num - 1
            if prev_number in dictionary:
                dictionary[num] = False
        max_length = 0
        for key,value in dictionary.items():
            length = 1
            if value == True:
                current = key
                while (current + 1) in dictionary:
                    current += 1
                    length += 1
            if max_length < length:
                max_length = length

        return max_length














        