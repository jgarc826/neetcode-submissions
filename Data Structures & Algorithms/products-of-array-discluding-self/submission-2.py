class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [0] * len(nums)
        running = 1
        for i in range(len(nums)):
            left[i] = running
            running *= nums[i]
        running = 1
        right = [0] * len(nums)
        for i in reversed(range(len(nums))):
            right[i] = running
            running *= nums[i]

        product = [None] * len(nums)

        for i in range(len(nums)):
            product[i] = left[i] * right[i]
    
        return product

    # 1 2 4 6

    # 1 1 2 8

    # 48 24 6 1 

        



            





        