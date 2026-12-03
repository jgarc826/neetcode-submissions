class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        dictionary = {}

        for number in nums:
            if number not in dictionary:
                dictionary[number] = 1
            else:
                dictionary[number] += 1

        max_index = len(nums)

        array = [None] * (max_index + 1)
        for key,value in dictionary.items():
            if array[value] == None:
                array[value] = [key]
            else:
                array[value].append(key)
        n = 0
        output = []
        for bucket_no in range(len(array) - 1, 0, -1):
            if array[bucket_no] == None:
                continue

            list_of_num = array[bucket_no]

            for num in list_of_num:
                output.append(num)
                n += 1
                if n == k:
                    return output

        
        return output

            
            


            






        
        
    

        
        