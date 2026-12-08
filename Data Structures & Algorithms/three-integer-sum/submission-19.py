class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = []
        for k in range(len(nums)):
            i = k + 1
            j = len(nums) - 1
            while i < j:
                if nums[i] + nums[j] + nums[k] == 0:
                    triplets = [nums[i],nums[j],nums[k]]
                    if triplets not in output:
                        output.append(triplets)
                        print(triplets)
                    i += 1
                    j -= 1
                elif nums[i] + nums[j] > -nums[k]:
                    j -= 1
                else:
                    i += 1
        return output


                 

                



        